"""Settings. Secrets come from this repo's .env (git-ignored); process environment wins over it."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import dotenv_values

REPO = Path(__file__).resolve().parents[2]
DEFAULT_DATA_DIR = "/home/ubuntu/wcbb-data"  # outside the repo
ODDS_BASE_URL = "https://api.the-odds-api.com/v4"


@dataclass(frozen=True)
class Config:
    data_dir: Path
    # repr=False: a config that reaches a log line must not carry a key
    odds_api_key: str = field(default="", repr=False)
    pushover_token: str = field(default="", repr=False)
    pushover_alert_user: str = field(default="", repr=False)  # Richard's own key, the only recipient
    healthcheck_url: str = field(default="", repr=False)  # anyone holding it can fake a ping
    odds_base_url: str = ODDS_BASE_URL

    @property
    def raw_dir(self) -> Path:
        return self.data_dir / "raw" / "odds"

    @property
    def state_dir(self) -> Path:
        return self.data_dir / "state"


def load_config() -> Config:
    env = {**dotenv_values(REPO / ".env"), **os.environ}
    return Config(
        data_dir=Path(env.get("WCBB_DATA_DIR") or DEFAULT_DATA_DIR),
        odds_api_key=env.get("ODDS_API_KEY") or "",
        pushover_token=env.get("PUSHOVER_TOKEN") or "",
        pushover_alert_user=env.get("PUSHOVER_ALERT_USER") or "",
        healthcheck_url=env.get("WCBB_HEALTHCHECK_URL") or "",
        odds_base_url=env.get("WCBB_ODDS_BASE_URL") or ODDS_BASE_URL,  # overridden only to test failures
    )
