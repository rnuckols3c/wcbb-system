"""Heartbeats and alerts, under <data>/state/:

    heartbeat/<job>.json   the last run: last attempt, last success, consecutive failures, detail
    runs.jsonl             one row per collector run, with its credits
    alerts.json            when each alert key was last accepted by Pushover
"""

from __future__ import annotations

import json
import logging
import os
from datetime import datetime
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

import httpx

from wcbb import pushover
from wcbb.config import Config

log = logging.getLogger(__name__)

ET = ZoneInfo("America/New_York")
FAILURES_BEFORE_ALERT = 2


def read_json(path: Path) -> dict[str, Any]:
    """A missing or damaged state file reads as empty: state must never stop a pull."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=1), encoding="utf-8")
    os.replace(tmp, path)


def heartbeat_path(cfg: Config, job: str) -> Path:
    return cfg.state_dir / "heartbeat" / f"{job}.json"


def record_heartbeat(cfg: Config, job: str, ok: bool, now: datetime, detail: Any) -> dict[str, Any]:
    hb = read_json(heartbeat_path(cfg, job))
    hb.update(job=job, last_attempt_utc=now.isoformat(), ok=ok, detail=detail)
    if ok:
        hb.update(last_success_utc=now.isoformat(), consecutive_failures=0)
    else:
        hb["consecutive_failures"] = int(hb.get("consecutive_failures") or 0) + 1
    write_json(heartbeat_path(cfg, job), hb)
    return hb


def alert(cfg: Config, client: httpx.Client, now: datetime, key: str, title: str, body: str, daily: bool) -> bool:
    """Send an alert unless `key` already went out: today (ET) if `daily`, ever if not. A send Pushover did
    not accept is not marked, so the next run tries again. Returns whether it was sent."""
    path = cfg.state_dir / "alerts.json"
    sent = read_json(path)
    last = sent.get(key)
    if last and (not daily or datetime.fromisoformat(last).astimezone(ET).date() == now.astimezone(ET).date()):
        return False
    if pushover.send(cfg, client, f"WCBB {title}", body) is None:
        return False
    write_json(path, {**sent, key: now.isoformat()})
    return True


def clear_alert(cfg: Config, key: str) -> None:
    path = cfg.state_dir / "alerts.json"
    sent = read_json(path)
    if sent.pop(key, None):
        write_json(path, sent)
