# Odds Collection

Step 2 of the plan in `docs/brief.md`, started 2026-12-19 on the recommendation in `docs/feasibility.md`. Collection only: nothing here decides, prices or alerts on a bet.

## What runs, and when

| Unit | What it does |
|---|---|
| `wcbb-odds.timer` | Every 10 minutes at `:05/10`, 08:05 to 23:05 ET, 91 runs a day. The schedule names `America/New_York`, so it follows daylight saving |
| `wcbb-odds.service` | One run of `python -m wcbb.odds`. `Nice=10`, `MemoryMax=256M`, 180-second limit |
| `wcbb-stale.timer` | Every 15 minutes at `:07/15` (`:07`, `:22`, `:37`, `:52`), 08:07 to 23:07 ET |
| `wcbb-stale.service` | One run of `python -m wcbb.stale`: is the odds heartbeat fresh? Reads local files only, no API call |
| `wcbb-failed@.service` | Started by systemd when either service fails. Sends the failure alert |

**Minutes chosen: `:05`, `:15`, `:25`, `:35`, `:45`, `:55`.** The men's odds pull starts on `:00/10` with its decision jobs right behind it, so these sit halfway between. `AccuracySec=5s` keeps systemd from drifting a start by up to a minute, its default. The job also yields to the men's live jobs for CPU (they run at `Nice=5`) and is killed before them if the VM runs out of memory. It is a light job, so it does run inside the men's protected windows; installs and restarts do not.

Each run:

1. Calls the free events endpoint for `basketball_wncaab` and stores the response.
2. Stops there if the account is below the credit floor, or if no game tips in the next 24 hours. A game already in play does not count. A tip time that cannot be read does count: a wasted pull costs 2 credits, a missed one is gone for good.
3. Otherwise makes one paid pull: `regions=us`, `markets=totals,spreads`, `oddsFormat=american`. Stores the response.
4. Logs the credits, checks the month's spend, and checks for new bookmakers.
5. If the run succeeded, skipped pulls included, pings the outside monitor when one is set (Outside ping, below).

A failed request is tried three times within the run. The feed usually lists games only on game day, so the last runs of an evening and some mornings will skip.

## Cost

| | Credits |
|---|---|
| Events call | 0 |
| Paid pull (2 markets x 1 region) | 2 |
| Day, at most (91 pulls) | 182 |
| 30-day month, at most | 5,460 |
| 31-day month, at most | 5,642 |

These are ceilings: every skipped run costs nothing. Credits come out of the account shared with the men's system.

**Guards:**

- Above 8,000 credits in a calendar month (UTC): one alert a day. Pulls continue. The count is the sum of `x-requests-last` over this repo's own runs, so the men's spend is not in it. December 2026 also counts the feasibility check's 295, entered by hand as the first row of `runs.jsonl`.
- `x-requests-remaining` below 500,000: pulls stop, with one alert a day. The free events call carries the header, so the check happens before any credit is spent. Pulls resume by themselves when the balance is back.

## Where it lands

Everything is under the folder set by `WCBB_DATA_DIR` in `.env`, by default `/home/ubuntu/wcbb-data`. It is outside the repo, so no git command can touch it, and it exists only on the VM.

The data sat in `/home/ubuntu/wcbb-system/data/` until 2026-12-19 and was moved unchanged, the feasibility check's raw files and scripts included. Three things still name the old folder: `docs/feasibility.md`, the scripts in `feasibility_scripts/`, and the `raw` field of `runs.jsonl` rows from before the move. Read `/home/ubuntu/wcbb-system/data/` there as `/home/ubuntu/wcbb-data/`.

| Path | What |
|---|---|
| `raw/odds/odds_api/events/<UTC date>/<HHMMSS>Z.json.gz` | Every events response |
| `raw/odds/odds_api/odds/<UTC date>/<HHMMSS>Z.json.gz` | Every odds response |
| `state/heartbeat/odds.json` | The latest odds run: last attempt, last success, failures in a row, detail |
| `state/heartbeat/stale.json` | The same for the staleness check |
| `state/runs.jsonl` | One row per run that reached the API: action, credits, the account's used and remaining |
| `state/alerts.json` | When each alert last went out |

Raw files use the feasibility check's envelope: `observed_at_utc`, the request URL and parameters (API key masked), the status, the response headers including the three `x-requests-*`, and the body. Error responses are stored too. Files are never changed or overwritten.

Odds responses include games in play. Anything downstream must compare `observed_at_utc` with the tip before calling a price pregame.

## Alerts

All go to `PUSHOVER_ALERT_USER` (Richard) only, titled `WCBB ...`.

| Alert | When |
|---|---|
| `WCBB odds job failing` | On the second failure in a row, then once a day until a run succeeds. Covers timeouts, memory kills and crashes as well as API errors |
| `WCBB odds stale` | Once when no odds run, good or failed, has finished for more than 25 minutes between 08:05 and 23:15 ET |
| `WCBB odds recovered` | Once when runs are back after a stale alert |
| `WCBB stale job failing` | The staleness check itself failed twice in a row, then once a day |
| `WCBB odds credits above plan` | Once a day while the month is above 8,000 |
| `WCBB odds pulls stopped: account credits low` | Once a day while the account is below 500,000 |
| `WCBB new book in the odds feed: KEY` | Once ever per bookmaker key outside `KNOWN_BOOKS` in `src/wcbb/odds.py`. The list starts as the 18 keys the feasibility check saw. The new book's odds are stored either way |

An alert Pushover does not accept is tried again on the next run.

**How staleness is timed.** Each morning the clock starts at 08:05, so the overnight gap never alerts; the first possible stale alert is at 08:37. A run that fails still writes its heartbeat, so it raises the failing alert, not the stale one.

## Outside ping

The alerts above all run on the VM, so none of them can report that the VM is down or has lost its network. For that, an outside monitor has to expect a ping and complain when it does not come. After each successful run the collector sends a plain GET to `WCBB_HEALTHCHECK_URL` if it is set in `.env`, and does nothing if it is not. A failed ping is logged and never fails the run. The URL is never logged.

No monitor is set up yet. To add one, with healthchecks.io as the example (any service that takes a GET works):

1. Create an account and a check named `WCBB odds`.
2. Give it a cron schedule: `5-55/10 8-22 * * *`, time zone `America/New_York`, grace time 25 minutes. The 23:05 run is not in that expression; its ping is extra and does no harm.
3. Choose where it notifies. Use Richard's own Pushover key or email, never the partner's.
4. Copy the check's ping URL into `/home/ubuntu/wcbb-system/.env` as `WCBB_HEALTHCHECK_URL=...`. Treat it as a secret: anyone who has it can fake a ping.
5. Nothing needs a restart. After the next run, `journalctl -u wcbb-odds -n 20` shows `healthcheck ping: HTTP 200` and the check turns green.

## Operating it

Stop collection, and start it again:

```
sudo systemctl disable --now wcbb-stale.timer wcbb-odds.timer
sudo systemctl enable --now wcbb-odds.timer wcbb-stale.timer
```

Stop both: with only the odds timer off, the staleness check alerts. An outside monitor, if set, has to be paused there.

Look at it:

```
systemctl list-timers 'wcbb-*'
journalctl -u wcbb-odds -n 50
cat ~/wcbb-data/state/heartbeat/odds.json
```

Deploy a change: develop in a git worktree, run the tests, merge to `main`, then in the live checkout run `git pull --ff-only` and `bash deploy/install.sh`. The package is an editable install, so merged Python code is live at the next run, before `install.sh`. The script refuses to run in the men's protected windows.

Test the failure alert without spending credits: point the service at a dead address with a temporary drop-in under `/run/systemd/system/wcbb-odds.service.d/` that sets `WCBB_ODDS_BASE_URL=http://127.0.0.1:9`, start it twice, then remove the drop-in and run `daemon-reload`.

Test the staleness alert during collection hours: just after an odds run, copy `state/heartbeat/odds.json`, set `last_attempt_utc` in it to an hour earlier, run `sudo systemctl start wcbb-stale`, put the copy back, and run it again.
