# Feasibility Check: Results

Run 2026-12-19, 18:31 to 18:36 ET, against `docs/feasibility-spec.md`. One-off calls by hand, nothing scheduled, men's system only read. **295 Odds API credits used** (limit 300). "Inferred" marks anything not measured directly.

## Recommendation: go with conditions, for collection only

**Start step 2 (collect odds). Do not start steps 3 to 5 as the brief describes them.** The women's market in this feed is a game-day market with no Pinnacle, and the men's Open and Night decisions have almost nothing to act on.

| Finding | Why it matters |
|---|---|
| At 22:00 ET the night before, 0 of 47 sampled regular-season games had a total at any book | Night has no slate |
| In those snapshots, no regular-season game had two core books before 22:00 the night before | Open has no slate either |
| The feed lists about 19% of Division I games (5% to 57% by day) | Inferred: about 1,000 games a season, against 5,640 played |
| Pinnacle: 0 totals in any sample | The men's preferred reference close does not exist here |
| The NCAA tournament is the exception: all 16 sampled games were up the night before, at all five books by late morning | The design that ports best applies to the part of the season the brief already distrusts |
| Credits are not a constraint | Collection is about 0.1% of the plan a month |

Conditions before any step 3 work:

1. **Check the books by hand.** At about 22:00 ET on a night before a full slate, open two or three of the five apps and count tomorrow's women's totals. If the books have them and the feed does not, the feed is the limit and another odds source is needed. If neither has them, the market is the limit. This check cannot tell the two apart.
2. **Redesign the decision time.** A game-day trigger (for example, the first pull with two core books on the day) instead of Open and Night. The gap between post and tip is hours, not a day.
3. **Fix a reference close without Pinnacle** (a core-book median), versioned before the first decision. CLV against it is a weaker yardstick than the men's.
4. **Re-measure after two weeks of 10-minute collection.** Suggested gate, for Richard to set before looking: a median of at least 15 games a day with two core books at least 2 hours before tip.
5. **Settle ratings.** Automated use of Barttorvik's women's JSON is disallowed by its robots.txt. Ask for permission, or plan to build ratings from box scores.

## 1. Odds coverage

Sport key `basketball_wncaab` confirmed, active. Division I games per day come from the wehoop schedule files (both teams in a Division I conference, ET dates).

### Games in the feed

From the historical events list at about 11:25, 15:25 and 18:55 ET, or from odds snapshots where marked *. An event can be in the feed only after tip (in play), so these are upper limits on what could be bet before the game.

| Date | Division I games | In the feed | Share |
|---|---|---|---|
| Thu 2025-01-16 | 87 | 18 | 21% |
| Sat 2025-02-15 | 129 | 7 | 5% |
| Mon 2025-11-03 (opening day) | 87 | 9 | 10% |
| Thu 2026-01-15 * | 82 | 16 | 20% |
| Sun 2026-01-18 | 44 | 25 | 57% |
| Sat 2026-02-14 * | 131 | 8 | 6% |
| Thu 2026-02-26 | 84 | 24 | 29% |
| Sun 2026-12-06 | 78 | 27 | 35% |
| Fri 2026-12-18 * (few snapshots) | 26 | 6 | 23% |
| Sat 2026-12-19 * | 71 | 14 | 20% |
| **Regular season, ten days** | **819** | **154** | **19%** |
| Fri 2025-03-21 (NCAA first round) | 19 | 14 | 74% |
| Fri 2026-03-20 (NCAA first round) | 18 | 16 | 89% |

Two of the calls for 11:30 ET (2025-02-15 and 2025-11-03) returned an older snapshot from before that day, so those two days rest on two samples. Upcoming slate: at 18:31 ET on Saturday 2026-12-19 the live feed held 6 games, all that night's, and none of Sunday's 69.

### Totals before tip, by book

Distinct games with both sides of a full-game total in any sampled snapshot before tip.

| Book (API key) | Region | 01-15 (Thu) | 02-14 (Sat) | 12-06 (Sun) | 12-18 (Fri) | 12-19 (Sat) | NCAA 03-20 |
|---|---|---|---|---|---|---|---|
| Any of the ten books queried | | 16 | 4 | 20 | 3 | 8 | 16 |
| DraftKings | us | 12 | 3 | 16 | 3 | 6 | 16 |
| FanDuel | us | 10 | 3 | 19 | 3 | 7 | 16 |
| Caesars (`williamhill_us`) | us | 15 | 3 | 8 | 1 | 7 | 16 |
| BetMGM | us | 15 | 4 | 16 | 1 | 3 | 16 |
| BetRivers | us | 0 | 4 | 15 | 3 | 5 | 16 |
| **All five bettor books** | | 0 | 3 | 6 | 0 | 1 | 16 |
| Pinnacle | eu | 0 | 0 | 0 | 0 | 0 | 0 |
| ESPN Bet (`espnbet`, now theScore Bet) | us2 | 11 | 3 | 18 | 3 | 8 | 15 |
| Fanatics | us | 13 | 4 | 0 | 0 | 0 | 16 |
| BetOnline (`betonlineag`) | us, also seen in eu | 9 | 2 | 7 | 1 | 5 | 0 |
| Division I games | | 82 | 131 | 78 | 26 | 71 | 18 |

- Dates are 2026. The tenth book queried was Bovada. The 12-19 column includes one game tipping 00:30 ET, which belongs to the 12-18 slate in the timing table.
- **Pinnacle** was also absent from a live `eu` call for moneylines, spreads and totals (6 games). It may quote women's games outside these samples; nothing here shows it.
- **Fanatics** quoted in January to March 2026 and in no December 2026 sample. Cause unknown.
- **Other books seen live:** Circa, LowVig, Bally Bet, Hard Rock, Fliff, BetWhale, William Hill (eu), Kalshi and Novig.

### Line timing

Hours before tip at the first sampled snapshot with a total: median, and the number of games in brackets. Slates roll at 06:00 ET, as in the men's system.

| Slate | Games with a total | Any book | DraftKings | FanDuel | Caesars | BetMGM | BetRivers | Visible 22:00 night before (at the five) | Two core books before tip | Of those, none of the five quoting at the trigger | Never at the five | Any book, median hours from 22:00 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-15 | 16 of 82 | 5.1 | 5.1 (12) | 5.1 (10) | 5.1 (15) | 4.6 (15) | - (0) | 0 (0) | 13 | 0 | 0 | +15.9 |
| 2026-02-14 | 4 of 131 | 3.3 | 4.6 (3) | 4.6 (3) | 4.6 (3) | 3.3 (4) | 3.3 (4) | 0 (0) | 4 | 0 | 0 | +12.9 |
| 2026-12-06 | 20 of 78 | 6.1 | 6.6 (16) | 4.1 (19) | 5.1 (8) | 5.1 (16) | 5.1 (15) | 0 (0) | 18 | 0 | 1 | +10.4 |
| 2026-12-18 | 4 of 26 | 5.8 | 5.1 (3) | 5.1 (3) | 4.1 (1) | 5.1 (1) | 5.1 (3) | not sampled | 3 | 0 | 1 | +15.9 |
| 2026-12-19 | 7 of 71 | 6.2 | 8.1 (6) | 3.1 (7) | 4.2 (7) | 1.1 (3) | 10.1 (5) | 0 (0) | 7 | 0 | 0 | +9.9 |
| NCAA 2026-03-20 | 16 of 18 | 18.8 | 18.8 (16) | 18.8 (16) | 18.8 (16) | 9.8 (16) | 18.8 (16) | 16 (16) | 16 | 0 | 0 | -0.1 |

- **These are "up by" times, not exact post times.** Snapshots were 1.5 to 10 or more hours apart, so the true first quote falls between the snapshot shown and the one before it. NCAA lines were up at the first snapshot taken (21:55 the night before) and may be much older.
- **A 22:00 ET Night decision** would see 0% of the regular-season slate (0 of 47 games that later had a total, 0 of 362 Division I games on those four days), and 16 of 18 on the NCAA day.
- **An Open-style trigger in the men's window** (08:45 to 22:00 ET the day before) would fire on no sampled regular-season game.
- **The same trigger moved to game day** would fire on 42 of those 47 games, with at least one of the five quoting every time (0% unbettable). Treat that as a lower bound: coarse snapshots hide short gaps. It means at least one of the five, not all of them. Four of the seven core books (DraftKings, FanDuel, Caesars, BetRivers) are the bettors' own.
- **Morning order, 2026-12-06:** at 08:25 DraftKings alone had 16 games. By 09:55 BetMGM and BetRivers had 15, FanDuel 8, Caesars 7. That falls inside the 08:30 to 10:00 ET quiet window, which limits heavy jobs, not light pulls.

Every sampled game is listed in Appendix A.

### Spreads, period markets, history

| Question | Answer |
|---|---|
| Spreads | Yes. On the live call, every one of the 6 games had spreads, at mostly the same books as totals |
| First half, first quarter, team totals | None returned for one game (Notre Dame at USC, 4.5 hours before tip, region `us`, six markets, 0 credits). One game is not proof of absence |
| First historical snapshot | **2024-11-12 21:15:38 UTC**. Earlier dates return empty and name this as the next snapshot |
| Historical odds cost | **10 credits** per snapshot for one market with a ten-book list. Empty snapshots are free |
| Historical events list cost | 1 credit |
| Snapshot spacing | 5 minutes |

## 2. Credit cost

### Measured cost per live call

| Call | Credits |
|---|---|
| `/v4/sports`, `/events` | 0 |
| Totals, `us` | 1 |
| Totals and spreads, `us` | 2 |
| Totals, `us,us2,eu,us_ex` | 4 |
| Moneylines, spreads and totals, `eu` | 3 |
| Six period markets, one event, `us`, nothing quoted | 0 |

That is markets times regions. The API documentation says a list of up to 10 `bookmakers` counts as one region; the historical calls confirmed it (10 credits with books from three regions). For live calls it is inferred.

### Monthly cost (30 days, computed from the rates above)

The median game day has its first tip at 11:00 to 12:00 ET and its last at about 21:00 to 22:00, so the window is 08:00 to 23:00 ET.

| Setup | 10 minutes, window (90 pulls a day) | 30 minutes, window (30) | 10 minutes, all day (144) |
|---|---|---|---|
| Totals, `us` | 2,700 | 900 | 4,320 |
| Totals and spreads, ten-book list (recommended) | 5,400 | 1,800 | 8,640 |
| Totals and spreads, `us,us2` | 10,800 | 3,600 | 17,280 |
| Three markets, `us,us2,eu,us_ex` (men's setup) | 32,400 | 10,800 | 51,840 |

| Account, from headers | Credits |
|---|---|
| Used this month before this check (2026-12-19 23:31 UTC) | 101,535 |
| Remaining after this check | 4,898,168 |
| Monthly limit (used plus remaining) | 5,000,000 |
| Projected December use at that pace (inferred) | about 166,000, or 3.3% |
| Recommended women's collection | 5,400 a month, or 0.11% |

Two men's credits landed between these calls, so header totals move by 297 while this check's own `x-requests-last` sums to 295.

### Backfill cost

The men's spacing: hourly from 09:00 to 23:00 ET, plus one snapshot a minute before each distinct tip. Request counts come from the wehoop schedules and cover every Division I tip. They are ceilings: only about a fifth of games are in the feed, empty snapshots are free, and the men's run skipped 20% as repeats.

| Period | Game days | Requests | Totals, ten books (10) | Totals and spreads, ten books (20) | Men's setup: 3 markets, `us,eu` (60) |
|---|---|---|---|---|---|
| 2024-11-12 to 2025-04-06 | 110 | 2,879 | 28,790 | 57,580 | 172,740 |
| 2025-11-03 to 2026-04-05 | 145 | 3,661 | 36,610 | 73,220 | 219,660 |
| **Two seasons** | **255** | **6,540** | **65,400** | **130,800** | **392,400** |
| 2026-11-01 to 2026-12-19 | 49 | 1,341 | 13,410 | 26,820 | 80,460 |

## 3. Results and box scores

**CollegeBasketballData: no sign of women's coverage.** This repo's `.env` has no CBBD key, so the API itself was not called.

| Evidence | Source |
|---|---|
| "women" and "gender" appear nowhere in the API specification (version 1.34.0, 48 paths) | Read 2026-12-19 |
| `/games` filters: date range, team, conference, season, season type, status, tournament. None selects women's | Same |
| The men's season pull held 6,006 games against Torvik's 6,013 men's games, so women's games are not mixed in | `cbb-system/docs/collector.md` |

Conclusion (inferred): men's only. One email to the site, or one call with a key, would settle it.

| Alternative | Coverage | History | Price | Terms |
|---|---|---|---|---|
| **wehoop / SportsDataverse** (recommended) | Schedules, finals, quarter scores, team and player box, play-by-play, as downloadable files | Schedule files 2001 to 2027 seasons; play-by-play from 2004 | Free | Data under CC BY 4.0, but the license "doesn't grant rights a source holds itself". The upstream is ESPN |
| SportsDataIO | Schedules, finals, quarter scores. No box-score endpoint listed for women's | Not stated | Not published | Bars automated access "not authorized by us"; points personal projects to its Discovery Lab |
| Sportradar v8 | All Division I: quarter scores, team and player box | Not stated | Not published | Key required |
| API Ninjas | Schedules, finals, quarter scores. No box scores listed | Free: this season. $39 to $59 a month: three earlier seasons. $99 to $149: all | As shown | Storing data not allowed below the Business plan, which conflicts with immutable raw |
| ESPN directly | Upstream of wehoop | - | - | Disney terms bar using a "robot, spider, script, or other automated means" |
| Sports Reference | Women's results | - | Custom data from $5,000 | Bars automated access "without our express written permission" |
| stats.ncaa.org | - | - | - | Returned 403, terms not read |

Measured on the wehoop schedule files:

| Season file | Division I games | Final | With quarter scores | With team box (flag) |
|---|---|---|---|---|
| 2025 | 5,302 | 5,289 | 5,289 | 5,282 |
| 2026 | 5,640 | 5,625 | 5,625 | 5,624 |
| 2027, to 2026-12-19 | 5,347 listed | 1,985 | 1,985 | 1,985 |

- **TBD tips:** 115 games in the 2027 file sit at 00:00 ET with `time_valid` false, the same trap as CBBD. This source flags them.
- **Duplicates:** no repeated game IDs. Nine cases of one pair listed twice within about two days across the first two seasons; those seen were replays after a postponement or suspension, or real home-and-home games.
- **Dropped games:** every past Division I game this season is final, postponed, canceled or suspended. A game removed from the source would not show in a single file, so this needs daily copies.
- **Freshness:** the 2027 file was rebuilt 2026-12-19 13:32 UTC. One build a day is inferred. That suits grading the next morning, not same-night grading.

## 4. Ratings and predictions

| Source | Reachable without login | Contents and history | Terms |
|---|---|---|---|
| **Barttorvik women's** (`/ncaaw/`) | Partly. Ratings and schedule pages loaded; `trank.php` returned a browser check, which was not bypassed | Adjusted offense and defense, Barthag, tempo, WAB; game predictions with score and win probability. Season list 2021 to 2027 | No terms page found. robots.txt, for all agents: `Disallow: /ncaaw/*.json`, plus box, results, matchup and time-machine pages; `Crawl-Delay: 10` |
| **KenPom** | No: 403 on every page tried, including terms | Public descriptions are men's only; no women's ratings found | Not read |
| **Silver Bulletin COOPER women's** | Summary only. The tables are "a benefit for paying subscribers" | All 363 teams in 2025-26; season-ending ratings back to 2002-03; in-season offense, defense and schedule ratings | Hosted on Substack, whose terms bar use that "crawls," "scrapes," or "spiders" any page. Its page was read once for this check and not stored |
| Her Hoop Stats | Top 10 only | Ratings; full list for subscribers; site launched fall 2017 | No terms page found |
| Massey | No: 403 | Not read | Not read |

- **The men's method does not carry over cleanly.** The men's collection reads `<season>_super_sked.json`. The women's equivalent falls under `/ncaaw/*.json`, which robots.txt disallows. Whether such a women's file exists was not tested for that reason.
- **The same robots.txt also has `Disallow: /*.json` for all agents**, which would cover the men's file too. Noted for Richard; nothing was changed.
- robots.txt also disallows the agents `ClaudeBot` and `anthropic-ai` from the whole site. Four of its pages were fetched once each with Claude's web reader in the same pass that read robots.txt. Nothing further was fetched except robots.txt itself, and no Torvik page content was stored.
- No source offers dated in-season women's ratings for past seasons that can be collected automatically. Point-in-time ratings for a backtest would have to be rebuilt from box scores, which the wehoop files make possible.

## 5. The market itself

| Question | Answer |
|---|---|
| Totals limits at the five books | No public source found. Richard can check by hand in the bet slip |
| Nearest public figures | Circa's posted app limits for the April 2024 title games: women's $20,000 sides and **$3,000 totals**; men's $50,000 sides and **$10,000 totals** ([Circa on X](https://x.com/CircaSports/status/1777027589372264675), read through search results) |
| | Circa, women's Sweet 16, March 2024: $500 on totals against $2,000 for men's (The Athletic, seen only in a search summary; the page blocked the check) |
| Sharpness of women's closing lines | No study of women's college lines found |
| Nearest research | Paul and Weinbach on the WNBA, 2007 to 2012: simple strategies did not earn significant returns, in a market they call thin |

Reading (inferred): Circa's women's totals limits ran at 25% to 30% of its men's limits at the most popular point of the season. Regular-season limits at the five are probably lower.

## Cost of plan steps 2 and 3

Effort is Claude Code working time, estimated; waiting for review and for games to be played is separate.

| Step | Credits | Effort |
|---|---|---|
| **2. Collection:** totals and spreads, ten-book list, every 10 minutes from 08:05 to 22:55 ET on `:05/10`, with heartbeat, failure alert and a daily wehoop copy | 5,400 a month (0.11% of the plan) | About 30 to 45 minutes including tests and deploy, then two weeks of collection before the re-measure |
| **3. Foundation** (only if the conditions are met): crosswalk, normalized tables, odds and results backfill | Up to 130,800 once for two seasons, plus up to 26,820 for this season to date | About 2 to 3 hours, of which about 35 minutes is the odds pull at the men's rate (inferred); plus Richard's review of the crosswalk |

Two historical seasons hold roughly 2,000 women's games with odds (inferred from the 19% share), and fewer with two core books well before tip. That is thin for one development season and one test season.

## Not answered

| Question | Why |
|---|---|
| Are the missing games absent at the books, or only in the feed? | Needs a look at the apps (condition 1) |
| Exact first-post times | Needs 5-minute history or live collection; the 300-credit limit allowed 30 historical odds calls |
| Period markets in general | One game, one region tested |
| CBBD women's coverage for certain | No key in this repo |
| Limits at the five, and sharpness of the close | No public source |
| KenPom's and Massey's terms; Sportradar's and SportsDataIO's prices | Blocked or not published |

## Raw data

Odds API, wehoop, CBBD documentation and other stored responses are in `data/raw/feasibility/SOURCE/` (git-ignored), in the men's envelope layout with `observed_at_utc` and request parameters, API key masked. The wehoop files are the original CSVs, gzipped, with a `meta.json`. Web pages read only for terms were not all stored. The scripts are in `data/feasibility_scripts/`.

## Appendix A: every sampled game

Hours before tip at the first sampled snapshot with a total. "From 22:00" is hours after 22:00 ET the night before the slate. Tips are ET.

| Slate | Tip | Game | Any book | From 22:00 | DraftKings | FanDuel | Caesars | BetMGM | BetRivers |
|---|---|---|---|---|---|---|---|---|---|
| 2026-01-15 | 11:00 | Albany Great Danes at Binghamton Bearcats | 0.1 | +12.9 | - | - | 0.1 | 0.1 | - |
| 2026-01-15 | 12:00 | Bryant Bulldogs at UMBC Retrievers | 1.1 | +12.9 | - | - | 1.1 | - | - |
| 2026-01-15 | 14:00 | Abilene Christian Wildcats at Cal Baptist Lancers | 0.1 | +15.9 | - | - | 0.1 | 0.1 | - |
| 2026-01-15 | 18:00 | California Golden Bears at Syracuse Orange | 0.1 | +19.9 | - | - | 0.1 | 0.1 | - |
| 2026-01-15 | 18:05 | Louisville Cardinals at Notre Dame Fighting Irish | 7.2 | +12.9 | 7.2 | 4.2 | 4.2 | 4.2 | - |
| 2026-01-15 | 18:30 | Vanderbilt Commodores at Mississippi St Bulldogs | 7.6 | +12.9 | 7.6 | 4.6 | 4.6 | 4.6 | - |
| 2026-01-15 | 19:00 | Florida Gators at Kentucky Wildcats | 5.1 | +15.9 | 5.1 | 5.1 | 5.1 | 5.1 | - |
| 2026-01-15 | 19:00 | Illinois Fighting Illini at Michigan Wolverines | 5.1 | +15.9 | 5.1 | 5.1 | 5.1 | 5.1 | - |
| 2026-01-15 | 19:00 | Miami Hurricanes at North Carolina Tar Heels | 5.1 | +15.9 | 1.1 | 5.1 | 5.1 | 1.1 | - |
| 2026-01-15 | 19:00 | Nebraska Cornhuskers at Michigan St Spartans | 5.1 | +15.9 | 5.1 | 5.1 | 5.1 | 5.1 | - |
| 2026-01-15 | 19:00 | Texas Longhorns at South Carolina Gamecocks | 5.1 | +15.9 | 5.1 | 5.1 | 5.1 | 5.1 | - |
| 2026-01-15 | 19:00 | Villanova Wildcats at UConn Huskies | 5.1 | +15.9 | 5.1 | 5.1 | 5.1 | 5.1 | - |
| 2026-01-15 | 20:00 | Virginia Cavaliers at Duke Blue Devils | 2.1 | +19.9 | 2.1 | - | - | 2.1 | - |
| 2026-01-15 | 21:00 | Alabama Crimson Tide at Auburn Tigers | 7.1 | +15.9 | 7.1 | 7.1 | 7.1 | 7.1 | - |
| 2026-01-15 | 21:00 | Oregon Ducks at Iowa Hawkeyes | 7.1 | +15.9 | 7.1 | 7.1 | 7.1 | 7.1 | - |
| 2026-01-15 | 21:00 | Maryland Terrapins at USC Trojans | 7.1 | +15.9 | 3.1 | - | 7.1 | 3.1 | - |
| 2026-02-14 | 13:00 | UConn Huskies at Marquette Golden Eagles | 2.1 | +12.9 | 2.1 | 2.1 | 2.1 | 2.1 | 2.1 |
| 2026-02-14 | 15:30 | Texas Tech Red Raiders at Oklahoma St Cowgirls | 4.6 | +12.9 | 4.6 | 4.6 | 4.6 | 4.6 | 4.6 |
| 2026-02-14 | 17:00 | Princeton Tigers at Cornell Big Red | 2.1 | +16.9 | - | - | - | 2.1 | 2.1 |
| 2026-02-14 | 20:30 | South Carolina Gamecocks at LSU Tigers | 9.6 | +12.9 | 5.6 | 9.6 | 5.6 | 5.6 | 5.6 |
| 2026-12-06 | 12:00 | Florida St Seminoles at Notre Dame Fighting Irish | 3.6 | +10.4 | 3.6 | 2.1 | 2.1 | 2.1 | 2.1 |
| 2026-12-06 | 13:00 | St. John's Red Storm at Xavier Musketeers | 1.6 | +13.4 | - | 1.6 | - | - | - |
| 2026-12-06 | 14:00 | Bellarmine Knights at Kentucky Wildcats | 5.6 | +10.4 | 5.6 | 2.6 | - | 4.1 | - |
| 2026-12-06 | 14:00 | Virginia Tech Hokies at Duke Blue Devils | 5.6 | +10.4 | 5.6 | 4.1 | 4.1 | 4.1 | 4.1 |
| 2026-12-06 | 14:00 | Elon Phoenix at North Carolina Tar Heels | 5.6 | +10.4 | 5.6 | 2.6 | - | 4.1 | 4.1 |
| 2026-12-06 | 14:00 | Minnesota Golden Gophers at Purdue Boilermakers | 5.6 | +10.4 | 5.6 | 4.1 | 4.1 | 4.1 | 4.1 |
| 2026-12-06 | 14:00 | South Alabama Jaguars at Vanderbilt Commodores | 5.6 | +10.4 | 5.6 | 2.6 | - | 4.1 | 4.1 |
| 2026-12-06 | 14:00 | Boston College Eagles at Virginia Cavaliers | 2.6 | +13.4 | - | - | - | - | - |
| 2026-12-06 | 15:00 | UTSA Roadrunners at Baylor Bears | 6.6 | +10.4 | 6.6 | 5.1 | - | 5.1 | 5.1 |
| 2026-12-06 | 15:00 | LSU Tigers at Northwestern St Demons | 6.6 | +10.4 | 6.6 | 3.6 | - | 5.1 | 5.1 |
| 2026-12-06 | 15:00 | UL Monroe Warhawks at Ole Miss Rebels | 6.6 | +10.4 | 6.6 | 3.6 | - | 5.1 | 5.1 |
| 2026-12-06 | 16:00 | Eastern Kentucky Colonels at Louisville Cardinals | 7.6 | +10.4 | 7.6 | 4.6 | - | 6.1 | 6.1 |
| 2026-12-06 | 16:00 | Penn State Nittany Lions at Michigan St Spartans | 7.6 | +10.4 | 7.6 | 4.6 | 6.1 | 6.1 | 6.1 |
| 2026-12-06 | 16:00 | Oklahoma St Cowgirls at South Carolina Gamecocks | 7.6 | +10.4 | 7.6 | 6.1 | 6.1 | 6.1 | 6.1 |
| 2026-12-06 | 16:00 | Gonzaga Bulldogs at Arizona St Sun Devils | 0.6 | +17.4 | - | 0.6 | - | 0.6 | - |
| 2026-12-06 | 17:00 | TCU Horned Frogs at Texas Longhorns | 8.6 | +10.4 | 8.6 | 7.1 | 7.1 | - | 7.1 |
| 2026-12-06 | 18:00 | Davidson Wildcats at NC State Wolfpack | 9.6 | +10.4 | 9.6 | 8.1 | - | 8.1 | 8.1 |
| 2026-12-06 | 18:00 | UCLA Bruins at Oregon Ducks | 9.6 | +10.4 | 9.6 | 8.1 | 8.1 | 8.1 | 8.1 |
| 2026-12-06 | 18:05 | Sam Houston St Bearkats at Mississippi St Bulldogs | 9.7 | +10.4 | 9.7 | 6.7 | - | 8.2 | 8.2 |
| 2026-12-06 | 19:00 | Wake Forest Demon Deacons at Auburn Tigers | 3.6 | +17.4 | - | 3.6 | 3.6 | - | - |
| 2026-12-18 | 18:00 | Baylor Bears at Tennessee Volunteers | 4.1 | +15.9 | 4.1 | 4.1 | 4.1 | - | 4.1 |
| 2026-12-18 | 19:00 | Western Illinois Leathernecks at Illinois Fighting Illini | 5.1 | +15.9 | 5.1 | 5.1 | - | 5.1 | 5.1 |
| 2026-12-18 | 20:30 | Belmont Bruins at Vanderbilt Commodores | 6.6 | +15.9 | 6.6 | 6.6 | - | - | 6.6 |
| 2026-12-18 | 00:30 | San Francisco Dons at Ball State Cardinals | 10.6 | +15.9 | - | - | - | - | - |
| 2026-12-19 | 14:05 | Gonzaga Bulldogs at Michigan St Spartans | 6.2 | +9.9 | 6.2 | 0.2 | 0.2 | - | 2.2 |
| 2026-12-19 | 14:05 | Wake Forest Demon Deacons at Virginia Tech Hokies | 6.2 | +9.9 | 6.2 | 0.2 | 4.2 | 4.2 | 2.2 |
| 2026-12-19 | 16:00 | BYU Cougars at Arizona Wildcats | 2.1 | +15.9 | - | 2.1 | 0.1 | 0.1 | - |
| 2026-12-19 | 17:00 | Iowa State Cyclones at Kansas St Wildcats | 3.1 | +15.9 | 1.1 | 3.1 | 1.1 | 1.1 | - |
| 2026-12-19 | 18:00 | Duke Blue Devils at Texas Longhorns | 10.1 | +9.9 | 10.1 | 10.1 | 10.1 | - | 10.1 |
| 2026-12-19 | 20:30 | South Carolina Gamecocks at UCLA Bruins | 12.6 | +9.9 | 12.6 | 12.6 | 12.6 | - | 12.6 |
| 2026-12-19 | 23:00 | Notre Dame Fighting Irish at USC Trojans | 15.1 | +9.9 | 15.1 | 15.1 | 15.1 | - | 15.1 |
| 2026-03-20 | 11:30 | Charleston Cougars at Duke Blue Devils | 13.6 | -0.1 | 13.6 | 13.6 | 13.6 | 13.6 | 13.6 |
| 2026-03-20 | 12:00 | UC San Diego Tritons at TCU Horned Frogs | 14.1 | -0.1 | 14.1 | 14.1 | 14.1 | 14.1 | 14.1 |
| 2026-03-20 | 13:30 | Virginia Tech Hokies at Oregon Ducks | 15.6 | -0.1 | 15.6 | 15.6 | 15.6 | 15.6 | 15.6 |
| 2026-03-20 | 14:00 | Nebraska Cornhuskers at Baylor Bears | 16.1 | -0.1 | 16.1 | 16.1 | 16.1 | 16.1 | 16.1 |
| 2026-03-20 | 14:30 | South Dakota St Jackrabbits at Washington Huskies | 16.6 | -0.1 | 16.6 | 16.6 | 16.6 | 16.6 | 16.6 |
| 2026-03-20 | 15:00 | Murray St Racers at Maryland Terrapins | 17.1 | -0.1 | 17.1 | 17.1 | 17.1 | 17.1 | 17.1 |
| 2026-03-20 | 15:30 | Gonzaga Bulldogs at Ole Miss Rebels | 17.6 | -0.1 | 17.6 | 17.6 | 17.6 | 17.6 | 17.6 |
| 2026-03-20 | 16:00 | Missouri St Bears at Texas Longhorns | 18.1 | -0.1 | 18.1 | 18.1 | 18.1 | 4.6 | 18.1 |
| 2026-03-20 | 17:30 | Holy Cross Crusaders at Michigan Wolverines | 19.6 | -0.1 | 19.6 | 19.6 | 19.6 | 6.1 | 19.6 |
| 2026-03-20 | 17:30 | Western Illinois Leathernecks at North Carolina Tar Heels | 19.6 | -0.1 | 19.6 | 19.6 | 19.6 | 6.1 | 19.6 |
| 2026-03-20 | 18:00 | Green Bay Phoenix at Minnesota Golden Gophers | 20.1 | -0.1 | 20.1 | 20.1 | 20.1 | 6.6 | 20.1 |
| 2026-03-20 | 18:00 | Jacksonville Dolphins at LSU Tigers | 20.1 | -0.1 | 20.1 | 20.1 | 20.1 | 6.6 | 20.1 |
| 2026-03-20 | 19:30 | Colorado St Rams at Michigan St Spartans | 21.6 | -0.1 | 21.6 | 21.6 | 21.6 | 8.1 | 21.6 |
| 2026-03-20 | 20:00 | Tennessee Volunteers at NC State Wolfpack | 22.1 | -0.1 | 22.1 | 22.1 | 22.1 | 8.6 | 22.1 |
| 2026-03-20 | 20:30 | Villanova Wildcats at Texas Tech Red Raiders | 22.6 | -0.1 | 22.6 | 22.6 | 22.6 | 9.1 | 22.6 |
| 2026-03-20 | 22:00 | Idaho Vandals at Oklahoma Sooners | 24.1 | -0.1 | 24.1 | 24.1 | 24.1 | 10.6 | 24.1 |

Snapshots used (ET): 01-14 13:55, 21:55, 23:05; 01-15 10:55, 13:55, 17:55; 02-13 21:55; 02-14 10:55, 14:55; 03-19 21:55; 03-20 11:25; 12-05 21:55; 12-06 08:25, 09:55, 11:25, 15:25; 12-18 13:55, 21:55; 12-19 07:55, 09:55, 11:55, 13:55, 15:55, 17:55.

## Appendix B: credit ledger

All times UTC, 2026-12-19. `B10` is the list `draftkings,fanduel,williamhill_us,betmgm,betrivers,pinnacle,espnbet,fanatics,betonlineag,bovada`. Odds calls also sent `oddsFormat=american`. Every call returned 200.

| # | Time | Endpoint | Params | used | remaining | last |
|---|---|---|---|---|---|---|
| 1 | 2026-12-19T23:31:04Z | `/v4/sports` | all=true | 101535 | 4898465 | 0 |
| 2 | 2026-12-19T23:31:05Z | `/v4/sports/basketball_wncaab/events` | - | 101535 | 4898465 | 0 |
| 3 | 2026-12-19T23:31:29Z | `/v4/sports/basketball_wncaab/odds` | regions=us markets=totals | 101536 | 4898464 | 1 |
| 4 | 2026-12-19T23:31:29Z | `/v4/sports/basketball_wncaab/odds` | regions=us markets=totals,spreads | 101538 | 4898462 | 2 |
| 5 | 2026-12-19T23:31:30Z | `/v4/sports/basketball_wncaab/odds` | regions=us,us2,eu,us_ex markets=totals | 101542 | 4898458 | 4 |
| 6 | 2026-12-19T23:33:08Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2024-03-22T16:00:00Z bookmakers=B10 markets=totals | 101544 | 4898456 | 0 |
| 7 | 2026-12-19T23:33:08Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2024-11-04T22:00:00Z bookmakers=B10 markets=totals | 101544 | 4898456 | 0 |
| 8 | 2026-12-19T23:33:08Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2024-11-10T18:00:00Z bookmakers=B10 markets=totals | 101544 | 4898456 | 0 |
| 9 | 2026-12-19T23:33:08Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2024-11-11T23:00:00Z bookmakers=B10 markets=totals | 101544 | 4898456 | 0 |
| 10 | 2026-12-19T23:33:09Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2024-11-12T23:30:00Z bookmakers=B10 markets=totals | 101554 | 4898446 | 10 |
| 11 | 2026-12-19T23:33:39Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-18T19:00:00Z bookmakers=B10 markets=totals | 101564 | 4898436 | 10 |
| 12 | 2026-12-19T23:33:39Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-19T03:00:00Z bookmakers=B10 markets=totals | 101574 | 4898426 | 10 |
| 13 | 2026-12-19T23:33:40Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-19T13:00:00Z bookmakers=B10 markets=totals | 101584 | 4898416 | 10 |
| 14 | 2026-12-19T23:33:40Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-19T15:00:00Z bookmakers=B10 markets=totals | 101594 | 4898406 | 10 |
| 15 | 2026-12-19T23:33:40Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-19T17:00:00Z bookmakers=B10 markets=totals | 101604 | 4898396 | 10 |
| 16 | 2026-12-19T23:33:40Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-19T19:00:00Z bookmakers=B10 markets=totals | 101614 | 4898386 | 10 |
| 17 | 2026-12-19T23:33:40Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-19T21:00:00Z bookmakers=B10 markets=totals | 101624 | 4898376 | 10 |
| 18 | 2026-12-19T23:33:40Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-19T23:00:00Z bookmakers=B10 markets=totals | 101634 | 4898366 | 10 |
| 19 | 2026-12-19T23:33:48Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-01-14T19:00:00Z bookmakers=B10 markets=totals | 101644 | 4898356 | 10 |
| 20 | 2026-12-19T23:33:48Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-01-15T03:00:00Z bookmakers=B10 markets=totals | 101654 | 4898346 | 10 |
| 21 | 2026-12-19T23:33:48Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-01-15T13:00:00Z bookmakers=B10 markets=totals | 101664 | 4898336 | 10 |
| 22 | 2026-12-19T23:33:48Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-01-15T16:00:00Z bookmakers=B10 markets=totals | 101674 | 4898326 | 10 |
| 23 | 2026-12-19T23:33:48Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-01-15T19:00:00Z bookmakers=B10 markets=totals | 101684 | 4898316 | 10 |
| 24 | 2026-12-19T23:33:49Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-01-15T23:00:00Z bookmakers=B10 markets=totals | 101694 | 4898306 | 10 |
| 25 | 2026-12-19T23:33:49Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-02-14T03:00:00Z bookmakers=B10 markets=totals | 101704 | 4898296 | 10 |
| 26 | 2026-12-19T23:33:49Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-02-14T13:00:00Z bookmakers=B10 markets=totals | 101714 | 4898286 | 10 |
| 27 | 2026-12-19T23:33:49Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-02-14T16:00:00Z bookmakers=B10 markets=totals | 101724 | 4898276 | 10 |
| 28 | 2026-12-19T23:33:49Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-02-14T20:00:00Z bookmakers=B10 markets=totals | 101734 | 4898266 | 10 |
| 29 | 2026-12-19T23:34:04Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-01-15T23:00:00Z | 101735 | 4898265 | 1 |
| 30 | 2026-12-19T23:34:04Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-01-16T16:30:00Z | 101736 | 4898264 | 1 |
| 31 | 2026-12-19T23:34:04Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-01-16T20:30:00Z | 101737 | 4898263 | 1 |
| 32 | 2026-12-19T23:34:04Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-01-17T00:00:00Z | 101738 | 4898262 | 1 |
| 33 | 2026-12-19T23:34:04Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-02-15T16:30:00Z | 101739 | 4898261 | 1 |
| 34 | 2026-12-19T23:34:04Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-02-15T20:30:00Z | 101740 | 4898260 | 1 |
| 35 | 2026-12-19T23:34:04Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-02-16T00:00:00Z | 101741 | 4898259 | 1 |
| 36 | 2026-12-19T23:34:04Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-03-21T15:30:00Z | 101742 | 4898258 | 1 |
| 37 | 2026-12-19T23:34:04Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-03-21T19:30:00Z | 101743 | 4898257 | 1 |
| 38 | 2026-12-19T23:34:04Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-03-21T23:00:00Z | 101744 | 4898256 | 1 |
| 39 | 2026-12-19T23:34:05Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-11-03T16:30:00Z | 101745 | 4898255 | 1 |
| 40 | 2026-12-19T23:34:05Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-11-03T20:30:00Z | 101746 | 4898254 | 1 |
| 41 | 2026-12-19T23:34:05Z | `/v4/historical/sports/basketball_wncaab/events` | date=2025-11-04T00:00:00Z | 101747 | 4898253 | 1 |
| 42 | 2026-12-19T23:34:05Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-01-18T16:30:00Z | 101748 | 4898252 | 1 |
| 43 | 2026-12-19T23:34:05Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-01-18T20:30:00Z | 101749 | 4898251 | 1 |
| 44 | 2026-12-19T23:34:05Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-01-19T00:00:00Z | 101750 | 4898250 | 1 |
| 45 | 2026-12-19T23:34:05Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-02-26T16:30:00Z | 101751 | 4898249 | 1 |
| 46 | 2026-12-19T23:34:05Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-02-26T20:30:00Z | 101752 | 4898248 | 1 |
| 47 | 2026-12-19T23:34:05Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-02-27T00:00:00Z | 101753 | 4898247 | 1 |
| 48 | 2026-12-19T23:34:06Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-03-20T15:30:00Z | 101754 | 4898246 | 1 |
| 49 | 2026-12-19T23:34:06Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-03-20T19:30:00Z | 101755 | 4898245 | 1 |
| 50 | 2026-12-19T23:34:06Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-03-20T23:00:00Z | 101756 | 4898244 | 1 |
| 51 | 2026-12-19T23:34:06Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-12-06T16:30:00Z | 101757 | 4898243 | 1 |
| 52 | 2026-12-19T23:34:06Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-12-06T20:30:00Z | 101758 | 4898242 | 1 |
| 53 | 2026-12-19T23:34:06Z | `/v4/historical/sports/basketball_wncaab/events` | date=2026-12-07T00:00:00Z | 101759 | 4898241 | 1 |
| 54 | 2026-12-19T23:34:24Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-06T03:00:00Z bookmakers=B10 markets=totals | 101769 | 4898231 | 10 |
| 55 | 2026-12-19T23:34:24Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-06T16:30:00Z bookmakers=B10 markets=totals | 101779 | 4898221 | 10 |
| 56 | 2026-12-19T23:34:24Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-06T20:30:00Z bookmakers=B10 markets=totals | 101789 | 4898211 | 10 |
| 57 | 2026-12-19T23:34:24Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-03-20T02:00:00Z bookmakers=B10 markets=totals | 101799 | 4898201 | 10 |
| 58 | 2026-12-19T23:34:24Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-03-20T15:30:00Z bookmakers=B10 markets=totals | 101809 | 4898191 | 10 |
| 59 | 2026-12-19T23:34:25Z | `/v4/sports/basketball_wncaab/odds` | regions=eu markets=h2h,spreads,totals | 101812 | 4898188 | 3 |
| 60 | 2026-12-19T23:34:25Z | `/v4/sports/basketball_wncaab/events/{id}/odds` | regions=us markets=totals_h1,spreads_h1,h2h_h1,totals_q1,spreads_q1,team_totals | 101812 | 4898188 | 0 |
| 61 | 2026-12-19T23:34:58Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-06T13:30:00Z bookmakers=B10 markets=totals | 101822 | 4898178 | 10 |
| 62 | 2026-12-19T23:34:58Z | `/v4/historical/sports/basketball_wncaab/odds` | date=2026-12-06T15:00:00Z bookmakers=B10 markets=totals | 101832 | 4898168 | 10 |
| | | | **Total, 62 calls** | | | **295** |
