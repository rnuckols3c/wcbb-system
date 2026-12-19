"""Women's odds collector: one run of `python -m wcbb.odds` (docs/collection.md).

Each run calls the free events endpoint, then makes one paid pull of totals and spreads (2 credits) unless
no game tips in the next 24 hours or the shared account is below the credit floor. Collection only: nothing
here decides, prices or alerts on a bet.
"""

from __future__ import annotations

import json
import logging
import sys
from datetime import datetime, timedelta, timezone
from typing import Any

import httpx

from wcbb import health
from wcbb.config import Config, load_config
from wcbb.http import FetchError, FetchResult, fetch, redact

log = logging.getLogger(__name__)

JOB = "odds"
SPORT = "basketball_wncaab"
ODDS_PARAMS = {"regions": "us", "markets": "totals,spreads", "oddsFormat": "american"}
LOOKAHEAD = timedelta(hours=24)
MONTHLY_CREDIT_ALERT = 8_000
CREDIT_FLOOR = 500_000

# Every bookmaker key the feasibility check saw in a women's response (2026-12-19). A key outside this list
# alerts once, ever; add it here once someone has looked at it.
KNOWN_BOOKS = frozenset({
    "ballybet", "betmgm", "betonlineag", "betrivers", "betwhale", "bovada", "circasports", "draftkings",
    "espnbet", "fanatics", "fanduel", "fliff", "hardrockbet", "kalshi", "lowvig", "novig", "williamhill",
    "williamhill_us",
})


def api_get(cfg: Config, client: httpx.Client, dataset: str, params: dict[str, str]) -> FetchResult:
    if not cfg.odds_api_key:
        raise RuntimeError("ODDS_API_KEY is not set")
    result = fetch(client, cfg.raw_dir, "odds_api", dataset, f"{cfg.odds_base_url}/sports/{SPORT}/{dataset}",
                   {**params, "apiKey": cfg.odds_api_key}, secret_params=("apiKey",))
    if not isinstance(result.body, list):
        raise FetchError(f"odds_api/{dataset}: the body is not a list (stored at {result.path})", result.headers)
    return result


def credit_header(headers: dict[str, str], name: str) -> int | None:
    try:
        return int(float(headers[f"x-requests-{name}"]))
    except (KeyError, ValueError):
        return None


def tips_soon(events: list[Any], now: datetime) -> int:
    """Games that tip in the next 24 hours. A tip that cannot be read counts: a wasted pull costs 2 credits,
    a missed one is gone for good."""
    n = 0
    for event in events:
        try:
            tip = datetime.fromisoformat(event["commence_time"])
            n += now <= tip <= now + LOOKAHEAD
        except (KeyError, TypeError, ValueError):
            n += 1
    return n


def unknown_books(events: list[Any]) -> list[str]:
    keys = {b.get("key") for e in events if isinstance(e, dict) for b in e.get("bookmakers") or [] if isinstance(b, dict)}
    return sorted(str(k) for k in keys - KNOWN_BOOKS if k)


def month_rows(cfg: Config, now: datetime) -> list[dict[str, Any]]:
    """This UTC month's rows of runs.jsonl."""
    try:
        lines = (cfg.state_dir / "runs.jsonl").read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    rows = []
    for line in lines:
        try:
            row = json.loads(line)
            if row["utc"].startswith(now.astimezone(timezone.utc).strftime("%Y-%m")):
                rows.append(row)
        except (ValueError, KeyError, TypeError, AttributeError):
            continue
    return rows


def log_run(cfg: Config, now: datetime, action: str, headers: dict[str, str], **extra: Any) -> dict[str, Any]:
    """Append this run and the three credit headers to runs.jsonl."""
    row = {"utc": now.isoformat(timespec="seconds"), "action": action, "credits": credit_header(headers, "last") or 0,
           "used": credit_header(headers, "used"), "remaining": credit_header(headers, "remaining"), **extra}
    cfg.state_dir.mkdir(parents=True, exist_ok=True)
    with (cfg.state_dir / "runs.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row) + "\n")
    return row


def run(cfg: Config, client: httpx.Client, now: datetime) -> dict[str, Any]:
    events = api_get(cfg, client, "events", {})
    remaining = credit_header(events.headers, "remaining")
    if remaining is None:  # fall back to the last value seen this month
        remaining = next((r["remaining"] for r in reversed(month_rows(cfg, now)) if r.get("remaining") is not None), None)
    if remaining is not None and remaining < CREDIT_FLOOR:
        health.alert(cfg, client, now, "credit_floor", "odds pulls stopped: account credits low",
                     f"x-requests-remaining is {remaining:,}, below {CREDIT_FLOOR:,}. The account is shared with the "
                     "men's system. Women's pulls resume by themselves when it is back above.", daily=True)
        return log_run(cfg, now, "stopped_credit_floor", events.headers, games=len(events.body))

    soon = tips_soon(events.body, now)
    if not soon:
        return log_run(cfg, now, "skipped_no_game_24h", events.headers, games=len(events.body))

    try:
        odds = api_get(cfg, client, "odds", ODDS_PARAMS)
    except FetchError as exc:
        log_run(cfg, now, "failed", exc.headers, games=len(events.body))  # a failed call can still cost credits
        raise
    row = log_run(cfg, now, "pulled", odds.headers, games=len(events.body), tips_24h=soon, odds_games=len(odds.body),
                  raw=str(odds.path))

    month = sum(r.get("credits") or 0 for r in month_rows(cfg, now))
    if month > MONTHLY_CREDIT_ALERT:
        health.alert(cfg, client, now, "credit_month", "odds credits above plan",
                     f"Women's spend this month (UTC) is {month:,} credits, above {MONTHLY_CREDIT_ALERT:,}. "
                     "Pulls continue.", daily=True)
    for key in unknown_books(odds.body):
        health.alert(cfg, client, now, f"new_book:{key}", f"new book in the odds feed: {key}",
                     f"Bookmaker key {key!r} is not in KNOWN_BOOKS (src/wcbb/odds.py). Its odds are being stored. "
                     "Add it to the list once looked at.", daily=False)
    return {**row, "month_credits": month}


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", stream=sys.stdout)
    logging.getLogger("httpx").setLevel(logging.WARNING)  # httpx logs full URLs at INFO, API key included
    cfg = load_config()
    try:
        with httpx.Client(timeout=15) as client:
            detail = run(cfg, client, datetime.now(timezone.utc))
    except Exception as exc:  # noqa: BLE001  any failure becomes a heartbeat and a failed unit
        error = redact(f"{type(exc).__name__}: {exc}")
        hb = health.record_heartbeat(cfg, JOB, False, datetime.now(timezone.utc), error)
        log.error("run failed (%d in a row): %s", hb["consecutive_failures"], error)
        return 1  # the unit fails, and OnFailure= runs wcbb.unitfail, which alerts
    health.record_heartbeat(cfg, JOB, True, datetime.now(timezone.utc), detail)
    health.clear_alert(cfg, f"failing:{JOB}")
    log.info("run ok: %s", json.dumps(detail))
    return 0


if __name__ == "__main__":
    sys.exit(main())
