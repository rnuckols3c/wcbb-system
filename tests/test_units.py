"""The schedule itself: minutes, window, limits."""

import re
from pathlib import Path

UNITS = Path(__file__).parents[1] / "deploy" / "systemd"


def test_timer_window_and_minutes():
    lines = re.findall(r"^OnCalendar=(.*)$", (UNITS / "wcbb-odds.timer").read_text(), re.M)
    assert lines == ["*-*-* 08..22:05/10:00 America/New_York", "*-*-* 23:05:00 America/New_York"]


def test_stale_timer_stays_off_the_mens_minutes():
    lines = re.findall(r"^OnCalendar=(.*)$", (UNITS / "wcbb-stale.timer").read_text(), re.M)
    assert lines == ["*-*-* 08..22:07/15:00 America/New_York", "*-*-* 23:07:00 America/New_York"]


def test_every_timed_service_alerts_and_is_capped():
    for timer in UNITS.glob("*.timer"):
        text = timer.with_suffix(".service").read_text()
        for line in ("OnFailure=wcbb-failed@%N.service", "Nice=10", "MemoryMax="):
            assert line in text
