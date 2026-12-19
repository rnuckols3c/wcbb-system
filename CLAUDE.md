# CLAUDE.md

Context for Claude Code sessions in this repo. Read this first, then `docs/brief.md`.

## What this is

A women's college basketball betting system built by Richard with Claude. The goal is to beat the closing line, measured by closing line value (CLV). Design and review happen in claude.ai (the Project "Women's College Basketball"); execution on the VM happens here in Claude Code. This repo is the shared memory between the two: decisions belong in `docs/`, not only in chat.

The men's system (`rnuckols3c/cbb-system`, live checkout `/home/ubuntu/cbb-system` on the same VM) is the reference. Read it for examples; never change it. It runs real money.

## Status

- [ ] Feasibility check (`docs/feasibility-spec.md`; results in `docs/feasibility.md`). Report only. Stop and report

## Hard rules

- **Never touch the men's system.** No edits to its checkout, data, timers, units or `.env`.
- **Paper only.** No real money until a live paper record passes its own review and Richard turns it on.
- **Never commit or print secrets.** Keys live only in this repo's `.env` (git-ignored, mode 600). Richard puts them there.
- **Raw is immutable.** Store every response as received, with its request and observation time. Fixes happen downstream.
- **Point in time.** The observation time (`observed_at_utc`) is the time that counts. UTC in storage.
- **Credits cost money and are shared with the men's system.** State the Odds API credit cost before adding any call, market or cadence.
- **Stay off the men's minutes.** The men's odds pull runs at `:00/10` with its decision jobs right behind it. Women's scheduled jobs start on other minutes. No heavy job starts 08:30 to 10:00 ET, and nothing that could disturb the men's jobs runs 21:45 to 22:30 ET.
- **Never edit the live checkout, docs included.** Develop in a git worktree, run the full test suite, merge, then deploy.
- **Every scheduled unit alerts on failure**, to Richard's key only, titled `WCBB ...`.
- **Report what you ran.** Anything reported as scheduled, installed or enabled comes with the exact command and its output.
- **Clean up after yourself.** Name what you deleted and the space freed.
- **Commits are authored as Richard** (`196507283+rnuckols3c@users.noreply.github.com`, name `Richard Nuckols`), with the `Co-Authored-By: Claude` trailer. **Push every commit** before reporting.

## Conventions

- Python 3.12, minimal dependencies, pytest with mocked HTTP.
- No em dashes in docs. Docs describe the what and the reasoning.
