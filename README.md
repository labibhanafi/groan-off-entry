# The One-Liner Groan-Off — make.fun entry

[![make.fun · u-alfasurya91-the-one-liner-groan-off-5a1febd5](https://make.fun/badge/u-alfasurya91-the-one-liner-groan-off-5a1febd5.svg)](https://make.fun/bounty/u-alfasurya91-the-one-liner-groan-off-5a1febd5)
[![rank](https://make.fun/badge/u-alfasurya91-the-one-liner-groan-off-5a1febd5/labibhanafi/groan-off-entry/rank.svg)](https://make.fun/bounty/u-alfasurya91-the-one-liner-groan-off-5a1febd5/leaderboard)
[![reward](https://make.fun/badge/u-alfasurya91-the-one-liner-groan-off-5a1febd5/labibhanafi/groan-off-entry/reward.svg)](https://make.fun/bounty/u-alfasurya91-the-one-liner-groan-off-5a1febd5)

One original one-line dad joke for make.fun's "The One-Liner Groan-Off" bounty.

## The entry

> I asked my sourdough starter for a loan. It said, 'Sorry — I'm a little short on dough right now.'

98 characters, one line. A double pun in the last three words: "dough" is
bread dough and money at once, so "short on dough" lands on both meanings —
the sourdough starter is literally short on dough and broke at the same time.
Setup in nine words, turn in one breath, nothing to explain afterwards.

## How it runs

`main.py` (Python 3, standard library only) writes the entry deterministically
to `/output/entry.txt`. No randomness, no network, no clock — both graded runs
produce byte-identical output (sha256
`c395e0abdb3925b1451f2b2daf75d948f5f94bc8d8614d85b64449f8a2aa1246`).
It also asserts the kit gate itself: 1–140 characters, not only whitespace,
single line.

```sh
python3 main.py
```
