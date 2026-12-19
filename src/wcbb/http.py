"""HTTP fetch that stores the response in raw storage before anything else (adapted from the men's http.py)."""

from __future__ import annotations

import logging
import re
import time
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

import httpx

from wcbb.raw_store import write_raw

log = logging.getLogger(__name__)

RETRY_STATUSES = {429, 500, 502, 503, 504}
DROP_HEADERS = {"set-cookie", "cookie", "authorization"}
REDACTED = "***"
_SECRET_QUERY = re.compile(r"(apiKey=)[^&\s'\"]+", re.IGNORECASE)


def redact(text: str) -> str:
    """Mask the API key in any text that might reach a log, heartbeat, or alert."""
    return _SECRET_QUERY.sub(rf"\1{REDACTED}", text)


class FetchError(RuntimeError):
    """A non-success response (already stored), or no response at all."""

    def __init__(self, message: str, headers: dict[str, str] | None = None):
        super().__init__(message)
        self.headers = headers or {}


@dataclass
class FetchResult:
    body: Any
    headers: dict[str, str]
    path: Path


def fetch(
    client: httpx.Client,
    raw_dir: Path,
    source: str,
    dataset: str,
    url: str,
    params: dict[str, Any],
    secret_params: tuple[str, ...] = (),
    attempts: int = 3,
    now: Callable[[], datetime] = lambda: datetime.now(timezone.utc),
) -> FetchResult:
    """GET a URL and store every response received, whatever its status and including ones that are
    retried, because "what the API said at this moment" is data. Raises FetchError if the last try failed."""
    safe_params = {k: (REDACTED if k in secret_params else v) for k, v in params.items()}
    error = FetchError(f"{source}/{dataset}: not tried")
    for attempt in range(1, attempts + 1):
        started_at = now()
        try:
            response = client.get(url, params=params)
        except httpx.HTTPError as exc:
            error = FetchError(redact(f"{source}/{dataset}: {type(exc).__name__}: {exc}"))
        else:
            observed_at = now()
            try:
                body, body_format = response.json(), "json"
            except ValueError:
                body, body_format = response.text, "text"
            headers = {k.lower(): v for k, v in response.headers.items() if k.lower() not in DROP_HEADERS}
            meta = {
                "request": {"url": url, "params": safe_params, "started_at_utc": started_at.isoformat()},
                "response": {"status_code": response.status_code, "headers": headers, "body_format": body_format},
            }
            path = write_raw(raw_dir, source, dataset, observed_at, meta, body)
            log.info("%s/%s -> %d stored %s", source, dataset, response.status_code, path)
            if response.is_success:
                return FetchResult(body, headers, path)
            error = FetchError(f"{source}/{dataset}: HTTP {response.status_code} (stored at {path})", headers)
            if response.status_code not in RETRY_STATUSES:
                break
        log.warning("attempt %d of %d failed: %s", attempt, attempts, error)
        if attempt < attempts:
            time.sleep(2**attempt)
    raise error
