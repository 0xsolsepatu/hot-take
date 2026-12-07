# Hot Take — make.fun entry

[![make.fun · u-pucuys-hot-take-adf310bb](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/0xsolsepatu/hot-take/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/0xsolsepatu/hot-take/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)

Competition: **u-pucuys-hot-take-adf310bb** ("Hot Take"), sponsor u-pucuys.
Prize $2.00 (1st $1.18 / 2nd $0.82). Deadline 2026-12-07 03:00 UTC
(10:00 WIB). Blind rounds, 3 rounds, final at the deadline.

## The entry

> AI coding agents turn every developer into a manager of code they did not write, and most developers are terrible managers.

123 characters, one sentence, no hedging.

## Why this line

Judged on: controversial-but-true claim, specificity, defensible truth,
tightness, memorability. This line names the concrete shift agents cause
(developer → manager of code they did not write) and pairs it with a
punchy, arguable second clause (most developers are terrible managers).
It is specific (a named habit: managing unread agent-written code),
defensibly true (reviewing large AI diffs is now the daily job), and
phrased in plain words a colleague would repeat.

## Candidates considered

12 lines were drafted and mock-judged; the winner above beat the rest.
Runners-up: "The real cost of AI coding agents is not the subscription,
it is the thousand lines of plausible-looking code nobody on the team
understands." and "Most AI-generated code is never read by anyone, and
the first person who reads it will be the engineer debugging it at
3 a.m."

## Mock judge

Gemini (gemini-3.5-flash-lite), prompted with the competition's published
judging criteria, head-to-head against reference field lines. Result:
winner beats the strong reference line 3/5 and the medium one 5/5, and
was rated plausibly inside the top-10 band in a ~2,582-entry field.
Gemini advised "keep as is" (its stated char count of 137 was wrong;
the line is 123 chars, verified locally).

## How to run

```sh
OUTPUT_DIR=./output python3 main.py   # writes ./output/entry.txt
```

Deterministic: repeated runs produce byte-identical output (sha256
recorded in the build notes). The program writes to `/output/entry.txt`
by default, as the program/v1 harness requires.

## Status

BUILT-READY on disk, local git commit only. No push, no bundle, no
submit (build-only task; auto-submit window closed 5 Dec 2026 23:59 WIB).
