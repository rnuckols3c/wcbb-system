import gzip
import json
from dataclasses import replace
from datetime import timedelta

import httpx
import pytest

from conftest import KEY, NOW, event
from wcbb import health, job, odds
from wcbb.http import FetchError
from wcbb.raw_store import read_raw, write_raw


def raw_files(cfg, dataset):
    return sorted((cfg.raw_dir / "odds_api" / dataset).glob("*/*.json.gz"))


# collector and raw storage

def test_pull_asks_for_the_agreed_call_and_stores_both_responses(cfg, client, api):
    row = odds.run(cfg, client, NOW)
    assert api.datasets == ["events", "odds"]
    assert api.calls[1][1] == {"regions": "us", "markets": "totals,spreads", "oddsFormat": "american", "apiKey": KEY}
    assert (row["action"], row["credits"], row["remaining"], row["month_credits"]) == ("pulled", 2, 4898000, 2)
    [path] = raw_files(cfg, "odds")
    assert str(path) == row["raw"] and len(raw_files(cfg, "events")) == 1
    env = read_raw(path)
    assert env["body"] == api.odds
    assert env["observed_at_utc"].endswith("+00:00")
    assert env["meta"]["request"]["params"] == {**odds.ODDS_PARAMS, "apiKey": "***"}
    assert {k for k in env["meta"]["response"]["headers"] if k.startswith("x-requests")} == {
        "x-requests-last", "x-requests-used", "x-requests-remaining"}
    assert KEY not in gzip.decompress(path.read_bytes()).decode()
    assert api.pushes == []


def test_raw_is_never_overwritten(cfg):
    paths = [write_raw(cfg.raw_dir, "s", "d", NOW, {}, i) for i in range(3)]
    assert [read_raw(p)["body"] for p in paths] == [0, 1, 2]
    assert [p.name for p in paths] == ["230500Z.json.gz", "230500Z_1.json.gz", "230500Z_2.json.gz"]


def test_every_response_is_stored_including_retried_errors(cfg, client, api):
    api.status["odds"] = 503
    with pytest.raises(FetchError, match="HTTP 503"):
        odds.run(cfg, client, NOW)
    assert len(raw_files(cfg, "odds")) == 3


def test_client_error_is_not_retried(cfg, client, api):
    api.status["events"] = 401
    with pytest.raises(FetchError, match="HTTP 401"):
        odds.run(cfg, client, NOW)
    assert api.datasets == ["events"]


def test_network_error_never_carries_the_key(cfg):
    def boom(request):
        raise httpx.ConnectError(f"cannot reach {request.url}")
    with httpx.Client(transport=httpx.MockTransport(boom)) as c, pytest.raises(FetchError) as err:
        odds.run(cfg, c, NOW)
    assert KEY not in str(err.value) and "apiKey=***" in str(err.value)


def test_config_repr_hides_keys(cfg):
    assert KEY not in repr(cfg) and "richard" not in repr(cfg)


# skip rule

@pytest.mark.parametrize("hours, pulled", [
    ([], False), ([-1], False), ([24.1], False), ([24], True), ([0], True), ([-1, 30, 5], True),
])
def test_paid_pull_only_when_a_game_tips_in_24_hours(cfg, client, api, hours, pulled):
    api.events = [event(h) for h in hours]
    row = odds.run(cfg, client, NOW)
    assert ("odds" in api.datasets) is pulled
    assert row["action"] == ("pulled" if pulled else "skipped_no_game_24h")
    assert row["credits"] == (2 if pulled else 0)


def test_unreadable_tip_counts_as_upcoming(cfg, client, api):
    api.events = [{"id": "x", "commence_time": None}]
    assert odds.run(cfg, client, NOW)["action"] == "pulled"


def test_body_that_is_not_a_list_fails_the_run(cfg, client, api):
    api.events = {"message": "oops"}
    with pytest.raises(FetchError, match="not a list"):
        odds.run(cfg, client, NOW)


# credit guard

def test_below_the_floor_stops_pulling_and_alerts_once_a_day(cfg, client, api):
    api.remaining = "499999"
    for minutes in (0, 10):
        assert odds.run(cfg, client, NOW + timedelta(minutes=minutes))["action"] == "stopped_credit_floor"
    assert "odds" not in api.datasets
    assert api.titles == ["WCBB odds pulls stopped: account credits low"]
    odds.run(cfg, client, NOW + timedelta(days=1))
    assert len(api.pushes) == 2


def test_at_the_floor_still_pulls_and_a_refill_resumes(cfg, client, api):
    api.remaining = "499999"
    odds.run(cfg, client, NOW)
    api.remaining = "500000"
    assert odds.run(cfg, client, NOW)["action"] == "pulled"


def test_missing_header_falls_back_to_this_months_last_value(cfg, client, api, add_runs):
    api.remaining = None
    add_runs({"utc": "2026-11-30T23:00:00+00:00", "remaining": 10})
    assert odds.run(cfg, client, NOW)["action"] == "pulled"  # last month's balance says nothing
    add_runs({"utc": "2026-12-19T22:00:00+00:00", "remaining": 10})
    assert odds.run(cfg, client, NOW)["action"] == "stopped_credit_floor"


def test_month_to_date_alert_above_8000_once_a_day(cfg, client, api, add_runs):
    add_runs({"utc": "2026-11-30T23:00:00+00:00", "credits": 9000}, {"utc": "2026-12-01T00:05:00+00:00", "credits": 7998})
    assert odds.run(cfg, client, NOW)["month_credits"] == 8000
    assert api.pushes == []
    assert odds.run(cfg, client, NOW)["month_credits"] == 8002
    odds.run(cfg, client, NOW)
    assert api.titles == ["WCBB odds credits above plan"]
    assert api.datasets.count("odds") == 3  # it warns, it does not stop


def test_failed_paid_call_still_logs_its_credits(cfg, client, api):
    api.status["odds"] = 422
    with pytest.raises(FetchError):
        odds.run(cfg, client, NOW)
    [row] = odds.month_rows(cfg, NOW)
    assert (row["action"], row["credits"]) == ("failed", 2)


# new bookmaker

def test_new_book_alerts_once_ever_to_richard_only(cfg, client, api):
    api.odds = [event(2, ["fanduel", "newbook"]), event(3, ["newbook"])]
    odds.run(cfg, client, NOW)
    odds.run(cfg, client, NOW + timedelta(days=3))
    assert api.titles == ["WCBB new book in the odds feed: newbook"]
    assert api.pushes[0]["user"] == "richard"


def test_alert_pushover_refused_is_tried_again(cfg, client, api):
    api.odds = [event(2, ["newbook"])]
    api.pushover_ok = False
    assert odds.run(cfg, client, NOW)["action"] == "pulled"
    api.pushover_ok = True
    odds.run(cfg, client, NOW)
    odds.run(cfg, client, NOW)
    assert len(api.pushes) == 2


# heartbeat

@pytest.fixture
def live(cfg, api, monkeypatch):
    """odds.main() against the fake API, at NOW."""
    real = httpx.Client
    monkeypatch.setattr(odds, "load_config", lambda: cfg)
    monkeypatch.setattr(job.httpx, "Client", lambda **kw: real(transport=httpx.MockTransport(api)))
    monkeypatch.setattr(job, "datetime", type("D", (job.datetime,), {"now": classmethod(lambda c, tz=None: NOW)}))


def test_main_writes_the_heartbeat_both_ways(cfg, api, live, caplog):
    path = health.heartbeat_path(cfg, "odds")
    api.status["events"] = 500
    assert odds.main() == 1 and odds.main() == 1
    hb = health.read_json(path)
    assert (hb["ok"], hb["consecutive_failures"]) == (False, 2) and "HTTP 500" in hb["detail"]
    api.status.clear()
    assert odds.main() == 0
    hb = health.read_json(path)
    assert (hb["ok"], hb["consecutive_failures"], hb["detail"]["action"]) == (True, 0, "pulled")
    assert KEY not in caplog.text and KEY not in json.dumps(hb)


# outside ping

PING = "https://ping.example/uuid-secret"


@pytest.mark.parametrize("url, status, pings", [(PING, 200, 1), (PING, 500, 0), ("", 200, 0)])
def test_ping_only_after_success_and_only_if_set(cfg, api, live, monkeypatch, url, status, pings):
    seen = []
    monkeypatch.setattr(odds.httpx, "get", lambda u, **kw: seen.append(u) or httpx.Response(200))
    monkeypatch.setattr(odds, "load_config", lambda: replace(cfg, healthcheck_url=url))
    api.status["events"] = status
    odds.main()
    assert seen == [PING] * pings


@pytest.mark.parametrize("error", [httpx.ConnectTimeout(PING), httpx.InvalidURL(PING)])
def test_failed_ping_does_not_fail_the_run_or_log_the_url(cfg, live, monkeypatch, caplog, error):
    def boom(u, **kw):
        raise error
    monkeypatch.setattr(odds.httpx, "get", boom)
    monkeypatch.setattr(odds, "load_config", lambda: replace(cfg, healthcheck_url=PING))
    assert odds.main() == 0
    assert "ping failed" in caplog.text and "uuid-secret" not in caplog.text
    assert "uuid-secret" not in repr(replace(cfg, healthcheck_url=PING))
