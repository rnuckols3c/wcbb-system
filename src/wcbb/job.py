"""What every scheduled job shares: logging, one HTTP client, a heartbeat either way, and an exit status that
makes systemd run wcbb.unitfail when the job failed."""

from __future__ import annotations

import json
import logging
import sys
from datetime import datetime, timezone
from typing import Any, Callable

import httpx

from wcbb import health
from wcbb.config import Config
from wcbb.http import redact

log = logging.getLogger(__name__)


def setup_logging() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s", stream=sys.stdout)
    logging.getLogger("httpx").setLevel(logging.WARNING)  # httpx logs full URLs at INFO, API key included


def run_job(cfg: Config, job: str, work: Callable[[Config, httpx.Client, datetime], dict[str, Any]]) -> int:
    try:
        with httpx.Client(timeout=15) as client:
            detail = work(cfg, client, datetime.now(timezone.utc))
    except Exception as exc:  # noqa: BLE001  any failure becomes a heartbeat and a failed unit
        error = redact(f"{type(exc).__name__}: {exc}")
        hb = health.record_heartbeat(cfg, job, False, datetime.now(timezone.utc), error)
        log.error("run failed (%d in a row): %s", hb["consecutive_failures"], error)
        return 1
    health.record_heartbeat(cfg, job, True, datetime.now(timezone.utc), detail)
    health.clear_alert(cfg, f"failing:{job}")
    log.info("run ok: %s", json.dumps(detail))
    return 0
