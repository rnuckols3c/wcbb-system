# Women's College Basketball: Brief and Handoff

Written 2026-12-19 in claude.ai, from the men's system's orchestration chat (Project "College Basketball"), for the new Project "Women's College Basketball" and for Claude Code sessions in this repo.

## What this is

A betting system for NCAA Division I women's college basketball, built by Richard with Claude, on the same principles as the men's system (`rnuckols3c/cbb-system`). The goal is the same: beat the closing line, measured by closing line value (CLV), and bet real money only after a live paper record passes a review fixed in advance.

The men's system is the reference implementation. Read it for examples; never change it. It runs real money for two bettors, so nothing done here may touch its code, data, timers or settings.

## Why women's

- Fewer people price women's games, so opening lines should be softer. That is where the men's system's edge comes from (the Open decision).
- Same season and calendar as the men's game, so it adds volume without a new operating rhythm.
- Known risks, decided up front:
  - **Limits.** Books likely cap women's bets lower and limit winners faster. A real edge may only scale to small stakes.
  - **A weaker yardstick.** In a thin market the closing line is less efficient, so CLV is a weaker measure of skill. Judge results against the close as a second yardstick (the men's v3 research spec uses both), and expect to need more bets.
  - **Workload.** More alerts for the two bettors.

## Decisions so far (Richard)

| Date | Decision |
|---|---|
| 2026-12-05 | Explore women's; start with a feasibility check before any build |
| 2026-12-19 | Separate repo (`rnuckols3c/wcbb-system`) and separate data folder, on the same VM as the men's system; separate claude.ai Project ("Women's College Basketball") for orchestration |
| 2026-12-19 | This season is paper only. Real money on women's is a next-season question unless a live record passes its own review sooner |
| 2026-12-19 | Start odds collection, totals and spreads, every 10 minutes 08:05-23:05 ET (`docs/collection.md`) |

## Shared resources and how to share them

- **VM:** AWS Lightsail `cbb-collector-8gb`, Ubuntu, 8 GB RAM, 2 vCPUs, 160 GB disk. Resized from 4 GB in mid-November 2026. The men's live checkout is `/home/ubuntu/cbb-system`. Give this system its own checkout and its own data folder; never write into the men's.
- **CPU is the scarce resource.** Two cores. The men's system refits at 08:42 ET and sends Open alerts from 08:45 that must go out within 30 seconds of a pull. The men's rule: no heavy job starts 08:30 to 10:00 ET. Women's heavy work follows the same rule.
- **Timers:** the men's odds pull runs every 10 minutes at `:00/10`, with its decision jobs right behind it. Women's scheduled jobs should not start on those minutes; offset them (for example `:05/10`) and say which minutes you chose.
- **Men's deploy windows:** nothing that could disturb the men's jobs 08:30 to 10:00 or 21:45 to 22:30 ET.
- **The Odds API:** same account and key as the men's system (in the men's `.env`; copy the key into this repo's own `.env` by hand, never through a transcript). Credits are shared, so every women's call draws on the men's budget. State the credit cost of anything before it runs on a schedule.
- **Pushover:** the men's system sends failure alerts to Richard's own key (`PUSHOVER_ALERT_USER`). Women's failure alerts go to the same key, titled `WCBB ...` so they are told apart. Never send anything to the partner's key.

## What carries over from the men's system

**As is, by copying and adapting** (each a module in `cbb-system/src/cbb/`):
- Raw storage of every response as received (`raw_store.py`, `http.py`), heartbeats and failure alerts (`health.py`, `pushover.py`, `unitfail.py`), systemd timer templates and the setup script (`deploy/`)
- The ledger, the daily decision audit, the build check, the reporting snapshot and connector pattern (`ledger.py`, `audit.py`, `normcache.py`, `reporting.py`, `connector.py`)
- Pricing and Kelly (`pricing.py`), alerts and bet-slip links (`alerts.py`), the real-money record and two-bettor flow (`real.py`, `realpage.py`), only when real money is ever on the table
- The review rule (`docs/review-spec.md`): six tests, 250 graded bets across 20 report days, fixed before the run

**Needs adapting:** the sport key (`basketball_wncaab` at the Odds API, to confirm), a new team crosswalk (every school's women's team is its own entity), tracks and names.

**Needs building, and this is where the work is:**
- **Results and box scores.** Whether CollegeBasketballData covers women's games is unknown. Paid sources (SportsDataIO, Sportradar) exist if it does not.
- **Ratings.** KenPom is men's only as far as is known. Barttorvik publishes women's data; Silver Bulletin publishes a women's rating. To confirm.
- **The model.** Engine, preseason prior and score distribution refit on women's games. The game differs: four 10-minute quarters (not halves), different pace and scoring, lower home-court advantage. Transfer and recruiting data for the prior will be thinner.
- **Odds history.** The Odds API's historical women's odds reportedly start on 2024-11-12: about two seasons, against five for men's. The blend and the backtests rest on far less, so the live paper record carries most of the weight.

## The plan

1. **Feasibility check** (report only; `docs/feasibility-spec.md`). Go or no-go.
2. **Start collecting women's odds early** if the check says go. Line history not captured is gone for good.
3. **Foundation.** Crosswalk, normalized tables, backfill of both odds seasons plus results further back.
4. **Model and backtest.** Port the men's v1 pieces and refit on women's games. With two odds seasons: develop on 2024-25, test once on 2025-26, pass rules written before the run.
5. **Live paper tracks.** Women's Open and Night totals at the five books, as their own tracks, never pooled with men's, with their own review under the same six tests.
6. **Real money** only after that review passes, with its own caps and probably smaller stakes.

## Lessons from the men's system (read before building)

Each of these cost something to learn.

**Data and time**
- Raw is immutable; fixes happen downstream. The observation time (`observed_at_utc`) is the time that counts for every decision. UTC in storage, ET only for game days and display.
- Schedules lie. The men's source (CBBD) listed TBD placeholder tips at 00:00 ET that fell on the wrong slate day, kept placeholders listed for a week after a game got a new ID, and silently dropped games. Plan for postponed, replaced and removed games from the start, and check the women's source for the same habits.
- Tips move after decisions. Keep both the tip known at the decision and the latest known tip.

**How decisions are timed**
- The men's Open decision fires at the first pull where two "core" books quote a game (a market-reading set that includes books the bettors do not use), then prices at the bettors' own books. If none of their books has the game then, Open skips it for good, and Night (22:00 ET the day before) picks it up. About 30% of men's Opens are skipped this way (57% on Sundays). A second look was researched twice and not adopted. Decide the women's trigger deliberately, with its effect on bettable books measured.
- The core book set fixes the market view and the closing-line fallback, so it must be fixed once and versioned. Changing it later changes every CLV number.

**Money**
- Store each bet's own unit and dollars at decision time. Never compute dollars from today's bankroll: the men's unit change ($50 to $75 on 2026-12-17) needed a fix because reports priced history at the current bankroll.
- Postponed games: one paper rule, decided early (the men's rule voids every decision for the slate day the game was not played on).

**Running it**
- Never edit the live checkout, docs included. Develop in a git worktree, run the full test suite, merge, then deploy.
- DuckDB: never parse every raw file in one `from_json` pass; batch by count and by bytes. Run heavy work in a heavy role with a memory cap. A build check that rebuilds a window from raw needs its own cap with headroom; big slates grow the boards.
- Every scheduled unit alerts on failure. Collector jobs that run often alert on the second consecutive failure, not the first.
- A new bookmaker key in the feed should alert once, not sit silently in an audit.
- Agent reports: anything an agent says it scheduled, installed or enabled must come with the exact command and its output. The men's 2026-12-04 session reported a reboot as scheduled when it was not.
- Commits are authored as Richard (`196507283+rnuckols3c@users.noreply.github.com`, name `Richard Nuckols`), with the `Co-Authored-By: Claude` trailer. Push every commit; the claude.ai side reads GitHub, not the VM.
- Secrets live only in `.env` (git-ignored, mode 600). Never print or commit them.

**Judging**
- CLV is the yardstick; wins and losses are context. Day-clustered standard errors, because bets on one slate move together.
- Pass rules are written before any run they judge, and a sealed holdout is used once.
- Postseason: the men's System Plays were weak in NCAA tournament games (CLV +0.27% against +3.45% in the regular season). Check the women's tournament separately before ever betting it.

## Where to read more in the men's repo

- `CLAUDE.md` (status, hard rules, layout), `docs/framework.md` (design), `docs/model-v1-spec.md` and `docs/model-v1.md` (the model and its tests)
- `docs/open.md`, `docs/night.md` (decision times), `docs/scale.md` (book timing, the second look)
- `docs/review-spec.md` (the real-money review), `docs/real-money.md` (the real-money flow, unit size)
- `docs/foundation.md` (data quirks: TBD tips, postponed and removed games, build checks)
