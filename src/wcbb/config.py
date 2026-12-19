"""Settings. Secrets come from this repo's .env (git-ignored); process environment wins over it."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import dotenv_values

REPO = Path(__file__).resolve().parents[2]
ODDS_BASE_URL = "https://api.the-odds-api.com/v4"


@dataclass(frozen=True)
class Config:
    data_dir: Path
    # repr=False: a config that reaches a log line must not carry a key
    odds_api_key: str = field(default="", repr=False)
    pushover_token: str = field(default="", repr=False)
    pushover_alert_user: str = field(default="", repr=False)  # Richard's own key, the only recipient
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
        data_dir=REPO / "data",
        odds_api_key=env.get("ODDS_API_KEY") or "",
        pushover_token=env.get("PUSHOVER_TOKEN") or "",
        pushover_alert_user=env.get("PUSHOVER_ALERT_USER") or "",
        odds_base_url=env.get("WCBB_ODDS_BASE_URL") or ODDS_BASE_URL,  # overridden only to test failures
    )
