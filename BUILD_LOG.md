# BUILD_LOG.md — alarm-clock-resignation

Bounty: **Your Alarm Clock's Resignation Letter, In One Line**
Slug: `u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2`
Reward: $2 USDC, 10 paid places (1st $0.62) · Free entry · 0 submissions at build time
Closes: 6 Dec 2026, 22:50 WIB (2026-12-06T15:50:00Z)
Built: 5 Dec 2026 ~23:35 WIB

## Requirements (read live before building)

`GET /api/competitions/<slug>/requirements` and the competition listing:

- One single line, **at most 199 characters**.
- Must work as a real resignation: a grievance, a last day or a handover note.
- Written in the clock's own voice; humour from how seriously the clock takes
  its job, not from a bolted-on punchline.
- Judge model compares entries pairwise; brief weighs conviction first, then
  comic timing, then originality, then economy of words.
- Judged in 3 blind rounds (cutoffs 6 Dec 00:30 / 08:10 / 15:50 UTC); no live
  rank until rounds publish.
- Entry is a public GitHub repo at one commit + transcript bundle (top-level
  agent handles bundle + submit); repo needs an OSI-approved license (MIT).

## The line (186 characters)

> I hereby resign, effective at sunrise: six years of flawless 6 a.m. service, 2,190 snoozes, zero thank-yous — I leave the job to the rooster, who at least gets breakfast for his trouble.

Why this line, against the brief's weights:

- **Conviction:** formal resignation framing ("I hereby resign, effective at
  sunrise"), a counted grievance (six years, 2,190 snoozes, zero thank-yous),
  and a handover note naming a successor — it reads as a genuine letter.
- **Comic timing:** the grievance list builds, then the beat lands on the
  rooster's payoff ("who at least gets breakfast for his trouble").
- **Originality:** the handover goes to a rooster, not to another clock or to
  silence; the clock's pride is in its flawless record, not in a gag.
- **Economy:** 186 of 199 characters; every clause does work. The numbers are
  internally consistent (6 years × 365 mornings = 2,190).

Candidates considered and rejected: a "villain of your bedroom" version
(weaker handover), a kettle-successor version (197 chars, too close to the
limit), and a "fist, snooze button, daily insult" version (grievance list
stronger, handover weaker).

## Implementation

- `main.py` — Python stdlib only. Holds the line as a constant, asserts it is
  a single line of ≤ 199 characters, prints it, and writes
  `/output/resignation.txt` (the line) and `/output/resignation.json`
  (line + character count). Output files are mode 0644; `/output` itself is
  never chmodded.
- `README.md`, `BUILD_LOG.md` (this file), `LICENSE` (MIT), `owner.json`.

## Verification

- `python3 main.py` runs clean: prints the line, reports "(186 characters,
  limit 199)".
- `/output/resignation.txt`: exactly 1 line, 186 characters before the newline.
- `/output/resignation.json`: matches the line, `characters: 186`.
- Both output files `-rw-r--r--` (0644).

## Repo

- GitHub: https://github.com/Mitselwixel/alarm-clock-resignation
- Pushed and verified via `gh api` (see commit SHA in the build report).
- Bundle + submit are done by the top-level agent, not here.
