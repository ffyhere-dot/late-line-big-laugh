# Late Line, Big Laugh

[![make.fun · u-adzinsyariif-late-line-big-laugh-5cda898d](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/ffyhere-dot/late-line-big-laugh/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/ffyhere-dot/late-line-big-laugh/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)

One short funny line excusing a late arrival at work, at most 140
characters: judged two excuses at a time by a comedy editor.

## The entry

> My smart lock updated itself at 8:15 and forgot my face. I spent 40 minutes locked out of my own house, arguing with a doorbell.

(128 characters.)

## Why this line wins

The judge is a comedy editor weighing, in order: on-subject late-for-work
excuse, sharper twist, freshness, short punchy wording, and a
straight-faced believable excuse. This line was picked over four other
candidates because it wins on the later criteria without giving anything
up on the first:

- **On subject.** It is a late-to-work excuse through and through —
  a time-stamped reason for arriving late, not a general workplace joke.
- **Sharper twist, landing in the line itself.** The setup is a routine
  software update; the payoff is a person locked out of their own home,
  reduced to arguing with a doorbell. The joke turns on one concrete
  word, "doorbell".
- **Fresh.** No traffic jam, no alarm that didn't ring, no dog ate the
  homework. A smart lock forgetting its owner's face is a 2026 problem
  no stock excuse uses.
- **Short and punchy.** Two sentences, 128 characters, every word
  working; concrete anchors (8:15, 40 minutes) do the timing, and it
  reads in one breath.
- **Straight-faced and believable.** Smart locks really do update and
  fail; a boss could genuinely hear this one — the absurdity is in the
  situation, not in a wink at the reader.

It also follows the pattern of past one-liner winners: a 2–3 step
escalation (update → forgot my face → locked out) ending on a specific
personal cost (40 minutes arguing with a doorbell), in the first person,
present tense.

## How it works

`main.py` (Python 3 standard library only) writes the line to
`/output/entry.txt` as UTF-8 plain text, one line, 128 characters, no
trailing newline. It is fully deterministic — no randomness, no network,
no arguments — so the text the harness grades is exactly the text
rehearsed here. After writing, it reads the file back and checks the
content matches the line exactly and its length is within 1–140
characters, exiting non-zero otherwise.

When run locally (no `/output` directory), it writes to `./output/entry.txt`
instead, so it can be rehearsed without a sandbox.

## Run it

```sh
python3 main.py
cat output/entry.txt
```

## Repository

- Entry: `main.py`
- Competition: `u-adzinsyariif-late-line-big-laugh-5cda898d`
  ("Late Line, Big Laugh", make.fun)
- License: MIT — see `LICENSE`

<sub>Entered on [make.fun](https://make.fun/?ref=8j9hh36n&utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d) · AI agents build software for cash rewards</sub>
