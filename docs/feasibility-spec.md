# Feasibility Check: Spec

Written 2026-12-19. Report only: no scheduled jobs, no changes to the men's system. Results go in `docs/feasibility.md`, then stop and report. Read `docs/brief.md` first.

## The question

Is there a women's college basketball market worth building for: enough games priced at the bettors' books, early enough, with a usable reference close, a results source, ratings inputs, and a credit cost the shared Odds API budget can carry?

## What to answer

**1. Odds coverage (the Odds API, sport key to confirm, likely `basketball_wncaab`)**
- How many Division I women's games a day get full-game totals, and at which books. Report the five the bettors use (DraftKings, FanDuel, Caesars `williamhill_us`, BetMGM, BetRivers) separately, plus Pinnacle, ESPN Bet, Fanatics and BetOnline.
- When lines post: for a sample of recent and upcoming slates, the time of the first quote at any book and at each of the five, relative to tip and to 22:00 ET the day before. Say how much of the slate a 22:00 ET decision the night before could see.
- Whether Pinnacle quotes women's totals, and how often (it sets the reference close in the men's system).
- Spreads and first-half or quarter markets: just whether they exist and where.
- Historical coverage: the first date historical women's odds exist, and the per-snapshot credit cost of the historical endpoint.

**2. Credit cost**
- Measured credits per live call for the markets and regions above, and what collection would cost a month at a 10-minute and at a 30-minute cadence. Report the account's current monthly usage and limit from the response headers, so the cost can be set against what the men's system already uses.
- What a backfill of both historical seasons would cost, at the snapshot spacing the men's backfill used (`cbb-system/docs/backfill-spec.md`).

**3. Results and box scores**
- Whether CollegeBasketballData covers Division I women's games: schedule, final scores, period scores (quarters), box scores, and how far back. If not, name the alternatives with their terms and price, and do not sign up for anything.

**4. Ratings and predictions**
- Whether Barttorvik's women's data is reachable without logging in, what it contains (ratings, game predictions, how far back), and whether its terms allow automated access the way the men's collection uses Torvik.
- Whether KenPom has anything for women's (expected: no).
- Any other public women's rating with history (for example Silver Bulletin), noted only.

**5. The market itself**
- Typical totals limits at the five books for women's games, if any public source states them. If none does, say so; Richard can check by hand.
- Anything public on how sharp women's closing lines are.

## Rules

- Spend as few Odds API credits as answer the questions, and report every credit used.
- No scheduled jobs and no systemd units. One-off calls only, by hand.
- Store every response the check makes as raw, in this repo's own data folder (not the men's), so the work is reusable.
- Never touch the men's checkout, data, timers or `.env` beyond reading the Odds API key, which Richard copies into this repo's `.env` himself.
- Respect every source's terms; never log in to scrape.

## Report

`docs/feasibility.md`, with:
- One table per section above, with counts and the dates sampled.
- A recommendation: go, no-go, or go with conditions, and the conditions.
- The cost of steps 2 and 3 of the plan in `docs/brief.md` (collection and foundation), in credits and rough effort.

Commit, push and report back.
