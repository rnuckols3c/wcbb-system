from datetime import timedelta

from conftest import NOW
from wcbb import health, unitfail

START = NOW - timedelta(seconds=5)


def fail(cfg, client, started=START, now=NOW, result="exit-code"):
    return unitfail.handle(cfg, client, "wcbb-odds", result, started, now)


def test_alerts_on_the_second_failure_not_the_first(cfg, client, api):
    health.record_heartbeat(cfg, "odds", False, NOW, "HTTP 500")
    assert not fail(cfg, client) and api.pushes == []
    health.record_heartbeat(cfg, "odds", False, NOW, "HTTP 500")
    assert fail(cfg, client)
    assert api.titles == ["WCBB odds job failing"]
    assert api.pushes[0]["user"] == "richard" and "HTTP 500" in api.pushes[0]["message"]
    health.record_heartbeat(cfg, "odds", False, NOW, "HTTP 500")
    assert not fail(cfg, client)  # same day: quiet
    assert fail(cfg, client, now=NOW + timedelta(days=1), started=START)  # still failing next day: again


def test_counts_a_run_that_died_before_its_heartbeat(cfg, client, api):
    health.record_heartbeat(cfg, "odds", True, NOW - timedelta(minutes=10), {})
    fail(cfg, client, result="oom-kill")
    assert api.pushes == []
    later = NOW + timedelta(minutes=10)
    assert fail(cfg, client, started=later - timedelta(seconds=5), now=later, result="timeout")
    assert "timeout" in api.pushes[0]["message"]


def test_a_success_between_failures_resets_the_count(cfg, client, api):
    for ok in (False, True, False):
        health.record_heartbeat(cfg, "odds", ok, NOW, "x")
        if not ok:
            fail(cfg, client)
    assert api.pushes == []
