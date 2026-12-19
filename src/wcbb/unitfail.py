"""Failure alert for a scheduled unit: `python -m wcbb.unitfail <unit>`, run by wcbb-failed@.service through
OnFailure= (adapted from the men's unitfail.py).

systemd starts this however the unit failed, including ways a job cannot report itself (timeout, memory
kill, crash at import); those are counted here. The alert goes out on the second consecutive failure, then
at most once a day until a run succeeds.
"""

from __future__ import annotations

import logging
import subprocess
import sys
from datetime import datetime, timezone

import httpx

from wcbb import health
from wcbb.config import Config, load_config


def unit_state(unit: str) -> tuple[str, datetime | None]:
    """(how the unit failed, when the failed run started), as far as systemd can say."""
    cmd = ["systemctl", "show", f"{unit}.service", "--timestamp=unix", "-p", "Result", "-p", "ExecMainStartTimestamp"]
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=10).stdout
        show = dict(line.split("=", 1) for line in out.splitlines() if "=" in line)
    except (OSError, subprocess.SubprocessError):
        show = {}
    try:
        started = datetime.fromtimestamp(int(show["ExecMainStartTimestamp"].removeprefix("@")), timezone.utc)
    except (KeyError, ValueError):
        started = None
    return show.get("Result", "unknown"), started


def handle(cfg: Config, client: httpx.Client, unit: str, result: str, started: datetime | None, now: datetime) -> bool:
    job = unit.removeprefix("wcbb-")
    hb = health.read_json(health.heartbeat_path(cfg, job))
    last = hb.get("last_attempt_utc")
    recorded = bool(last and started and datetime.fromisoformat(last) >= started and not hb.get("ok"))
    if not recorded:  # the job died before it could write its own heartbeat
        hb = health.record_heartbeat(cfg, job, False, now, f"unit ended with result {result}")
    n = hb["consecutive_failures"]
    if n < health.FAILURES_BEFORE_ALERT:
        logging.info("%s: failure %d in a row, below the alert count", unit, n)
        return False
    body = f"{unit}.service has failed {n} times in a row ({result}).\n{hb['detail']}\njournalctl -u {unit} -n 50"
    return health.alert(cfg, client, now, f"failing:{job}", f"{job} job failing", body, daily=True)


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", stream=sys.stdout)
    logging.getLogger("httpx").setLevel(logging.WARNING)
    if len(sys.argv) != 2:
        print("usage: python -m wcbb.unitfail <unit>", file=sys.stderr)
        return 2
    unit = sys.argv[1].removesuffix(".service")
    with httpx.Client() as client:
        handle(load_config(), client, unit, *unit_state(unit), datetime.now(timezone.utc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
