import json
from datetime import datetime, timedelta, timezone
from urllib.parse import parse_qs

import httpx
import pytest

from wcbb.config import Config

NOW = datetime(2026, 12, 19, 23, 5, tzinfo=timezone.utc)  # 18:05 ET
KEY = "SECRETKEY"


def event(hours, books=()):
    tip = (NOW + timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {"id": f"g{hours}", "commence_time": tip, "bookmakers": [{"key": b, "markets": []} for b in books]}


class Api:
    """Fake Odds API and Pushover behind one transport."""

    def __init__(self):
        self.events = [event(2)]
        self.odds = [event(2, ["draftkings"])]
        self.remaining = "4898000"
        self.status = {}  # dataset -> status code
        self.pushover_ok = True
        self.calls = []  # (dataset, query params)
        self.pushes = []  # form fields

    def __call__(self, request):
        if request.url.host == "api.pushover.net":
            self.pushes.append({k: v[0] for k, v in parse_qs(request.content.decode()).items()})
            return httpx.Response(200 if self.pushover_ok else 500, json={"status": int(self.pushover_ok), "request": "r1"})
        dataset = request.url.path.rsplit("/", 1)[1]
        self.calls.append((dataset, dict(request.url.params)))
        headers = {"x-requests-last": "2" if dataset == "odds" else "0", "x-requests-used": "102000"}
        if self.remaining is not None:
            headers["x-requests-remaining"] = self.remaining
        body = self.events if dataset == "events" else self.odds
        return httpx.Response(self.status.get(dataset, 200), json=body, headers=headers)

    @property
    def datasets(self):
        return [d for d, _ in self.calls]

    @property
    def titles(self):
        return [p["title"] for p in self.pushes]


@pytest.fixture
def api():
    return Api()


@pytest.fixture
def client(api):
    with httpx.Client(transport=httpx.MockTransport(api)) as c:
        yield c


@pytest.fixture
def cfg(tmp_path):
    return Config(data_dir=tmp_path, odds_api_key=KEY, pushover_token="tok", pushover_alert_user="richard")


@pytest.fixture(autouse=True)
def no_sleep(monkeypatch):
    monkeypatch.setattr("time.sleep", lambda s: None)


@pytest.fixture
def add_runs(cfg):
    def add(*rows):
        cfg.state_dir.mkdir(parents=True, exist_ok=True)
        with (cfg.state_dir / "runs.jsonl").open("a") as fh:
            fh.writelines(json.dumps(r) + "\n" for r in rows)
    return add
