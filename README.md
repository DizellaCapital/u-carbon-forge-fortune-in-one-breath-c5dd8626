# Fortune in One Breath

[![make.fun · u-carbon-forge-fortune-in-one-breath-c5dd8626](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![rank](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/DizellaCapital/u-carbon-forge-fortune-in-one-breath-c5dd8626/rank.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)
[![reward](https://make.fun/badge/u-carbon-forge-fortune-in-one-breath-c5dd8626/DizellaCapital/u-carbon-forge-fortune-in-one-breath-c5dd8626/reward.svg)](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-fortune-in-one-breath-c5dd8626)

Entry for the [make.fun bounty "Fortune in One Breath"](https://make.fun/bounty/u-carbon-forge-fortune-in-one-breath-c5dd8626) — one line of fortune-cookie wisdom for a human living in 2026, short enough for a paper slip.

## The line

> You will not remember the scroll, only the evening you put the phone down.

74 characters, one sentence. A second-person prophecy with two concrete 2026 artifacts — the scroll and the phone — and a turn at the end: what lasts is not the feed, but the one evening you set the phone aside and stayed.

Gate check, verified locally: `main.py` writes 75 bytes (74 characters plus
the trailing newline) to `entry.txt`, inside the sealed 1–80 character gate,
UTF-8, a single line.

## How it runs

`main.py` (Python standard library only) writes that one line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` by default):

```sh
python3 main.py
```
