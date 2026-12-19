"""Pushover delivery. One recipient: PUSHOVER_ALERT_USER, Richard's own key. Keys travel only in the POST
body, never in a URL or a log line."""

from __future__ import annotations

import logging

import httpx

from wcbb.config import Config

log = logging.getLogger(__name__)

URL = "https://api.pushover.net/1/messages.json"


def send(cfg: Config, client: httpx.Client, title: str, body: str) -> str | None:
    """Send one message. Returns Pushover's request id, or None if it was not accepted. Never raises."""
    if not (cfg.pushover_token and cfg.pushover_alert_user):
        log.error("pushover is off (no token or alert key); not sent: %s", title)
        return None
    data = {"token": cfg.pushover_token, "user": cfg.pushover_alert_user, "title": title[:250], "message": body[:1024]}
    try:
        resp = client.post(URL, data=data, timeout=15)
        reply = resp.json()
        if resp.is_success and reply.get("status") == 1:
            log.info("pushover accepted %r request=%s", title, reply.get("request"))
            return str(reply.get("request"))
        log.error("pushover refused %r: HTTP %d %s", title, resp.status_code, reply.get("errors"))
    except (httpx.HTTPError, ValueError, AttributeError) as exc:
        log.error("pushover send failed for %r: %s", title, type(exc).__name__)  # exception text can carry the request
    return None
