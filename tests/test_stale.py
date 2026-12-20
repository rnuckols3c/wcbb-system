from datetime import datetime

import pytest

from wcbb import health, stale


def et(hhmm, day=19):
    h, m = map(int, hhmm.split(":"))
    return datetime(2026, 12, day, h, m, tzinfo=health.ET)


def beat(cfg, when, ok=True):
    health.record_heartbeat(cfg, "odds", ok, when, "x")


def test_alerts_once_when_stale_and_once_on_recovery(cfg, client, api):
    beat(cfg, et("18:05"))
    states = [stale.check(cfg, client, et(t))["state"] for t in ("18:22", "18:30", "18:37", "18:52")]
    assert states == ["fresh", "fresh", "stale", "stale"]
    beat(cfg, et("18:55"))
    assert [stale.check(cfg, client, et(t))["state"] for t in ("19:07", "19:15")] == ["recovered", "fresh"]
    assert api.titles == ["WCBB odds stale", "WCBB odds recovered"]
    assert {p["user"] for p in api.pushes} == {"richard"}
    assert stale.check(cfg, client, et("19:37"))["state"] == "stale"  # a new episode alerts again
    assert len(api.pushes) == 3


@pytest.mark.parametrize("now, state", [
    ("08:07", "waiting_for_first_run"), ("08:30", "waiting_for_first_run"), ("08:37", "stale"),
    ("23:15", "stale"), ("23:16", "outside_window"), ("03:00", "outside_window"),
])
def test_window_and_the_overnight_gap(cfg, client, now, state):
    beat(cfg, et("23:05", day=18))
    assert stale.check(cfg, client, et(now))["state"] == state


def test_no_heartbeat_at_all_is_stale(cfg, client, api):
    assert stale.check(cfg, client, et("12:07"))["state"] == "stale"
    assert "never" in api.pushes[0]["message"]


def test_a_failing_job_is_not_stale(cfg, client, api):
    beat(cfg, et("12:05"), ok=False)
    assert stale.check(cfg, client, et("12:07"))["state"] == "fresh"


def test_stale_overnight_recovers_next_morning(cfg, client, api):
    beat(cfg, et("22:25"))
    stale.check(cfg, client, et("23:07"))
    assert stale.check(cfg, client, et("08:07", day=20))["state"] == "waiting_for_first_run"
    beat(cfg, et("08:15", day=20))
    stale.check(cfg, client, et("08:22", day=20))
    assert api.titles == ["WCBB odds stale", "WCBB odds recovered"]


def test_unaccepted_alerts_are_retried(cfg, client, api):
    beat(cfg, et("12:05"))
    api.pushover_ok = False
    stale.check(cfg, client, et("12:37"))
    api.pushover_ok = True
    stale.check(cfg, client, et("12:52"))
    beat(cfg, et("12:55"))
    api.pushover_ok = False
    stale.check(cfg, client, et("13:07"))
    api.pushover_ok = True
    stale.check(cfg, client, et("13:08"))
    assert api.titles == ["WCBB odds stale"] * 2 + ["WCBB odds recovered"] * 2
