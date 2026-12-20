"""Staleness check: `python -m wcbb.stale` (docs/collection.md, Alerts).

A failing odds run alerts by itself; this catches runs that never start. It alerts once when the odds
heartbeat (success or failure) goes quiet during collection hours, and once when it is back.
"""

from __future__ import annotations

import sys
from datetime import datetime, time, timedelta
from typing import Any

import httpx

from wcbb import health, pushover
from wcbb.config import Config, load_config
from wcbb.job import run_job, setup_logging

WATCHED = "odds"
MAX_AGE = timedelta(minutes=25)
WINDOW_START, WINDOW_END = time(8, 5), time(23, 15)  # ET
KEY = f"stale:{WATCHED}"


def check(cfg: Config, client: httpx.Client, now: datetime) -> dict[str, Any]:
    beat = health.read_json(health.heartbeat_path(cfg, WATCHED)).get("last_attempt_utc")
    last = datetime.fromisoformat(beat) if beat else None
    detail = {"last_attempt_utc": beat}
    et = now.astimezone(health.ET)

    if last and now - last <= MAX_AGE:
        if KEY not in health.read_json(cfg.state_dir / "alerts.json"):
            return {"state": "fresh", **detail}
        body = f"The odds job is running again. Last run {last.astimezone(health.ET):%a %H:%M} ET."
        if pushover.send(cfg, client, "WCBB odds recovered", body) is not None:
            health.clear_alert(cfg, KEY)  # not cleared if the send failed, so the next check tries again
        return {"state": "recovered", **detail}

    if not WINDOW_START <= et.time() <= WINDOW_END:
        return {"state": "outside_window", **detail}
    # The night's gap does not count: the clock starts at the day's first scheduled run.
    opened = datetime.combine(et.date(), WINDOW_START, health.ET)
    if now - opened <= MAX_AGE:
        return {"state": "waiting_for_first_run", **detail}
    seen = f"{last.astimezone(health.ET):%a %b %d %H:%M} ET" if last else "never"
    health.alert(cfg, client, now, KEY, "odds stale",
                 f"No odds run in over {MAX_AGE.seconds // 60} minutes. Last run: {seen}.\n"
                 "systemctl list-timers 'wcbb-*'\njournalctl -u wcbb-odds -n 50", daily=False)
    return {"state": "stale", **detail}


def main() -> int:
    setup_logging()
    return run_job(load_config(), "stale", check)


if __name__ == "__main__":
    sys.exit(main())
