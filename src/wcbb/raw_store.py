"""Immutable raw storage (adapted from the men's raw_store.py; same envelope).

    <data>/raw/odds/<source>/<dataset>/<YYYY-MM-DD UTC>/<HHMMSS>Z.json.gz

Files are never modified or overwritten (a name collision gets a counter), writes are atomic, and
callers pass secrets already redacted.
"""

from __future__ import annotations

import gzip
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ENVELOPE_VERSION = 1


def write_raw(raw_dir: Path, source: str, dataset: str, observed_at: datetime, meta: dict[str, Any], body: Any) -> Path:
    """Write one raw envelope. Returns the path written."""
    if observed_at.tzinfo is None:
        raise ValueError("timestamps must be timezone-aware")
    ts = observed_at.astimezone(timezone.utc)
    folder = raw_dir / source / dataset / ts.strftime("%Y-%m-%d")
    folder.mkdir(parents=True, exist_ok=True)
    stem = ts.strftime("%H%M%S") + "Z"
    envelope = {
        "envelope_version": ENVELOPE_VERSION,
        "source": source,
        "dataset": dataset,
        "observed_at_utc": ts.isoformat(),
        "meta": meta,
        "body": body,
    }
    payload = gzip.compress(json.dumps(envelope, separators=(",", ":")).encode("utf-8"))

    fd, tmp = tempfile.mkstemp(dir=folder, prefix=".tmp_", suffix=".json.gz")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(payload)
            fh.flush()
            os.fsync(fh.fileno())
        counter = 0
        while True:
            final = folder / (f"{stem}_{counter}.json.gz" if counter else f"{stem}.json.gz")
            try:
                os.link(tmp, final)  # fails if the name is taken; never overwrites
                return final
            except FileExistsError:
                counter += 1
    finally:
        os.unlink(tmp)


def read_raw(path: Path) -> dict[str, Any]:
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        return json.load(fh)
