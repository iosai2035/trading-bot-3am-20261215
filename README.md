[![make.fun](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![rank](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/iosai2035/trading-bot-3am-20261215/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)
[![reward](https://make.fun/badge/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205/iosai2035/trading-bot-3am-20261215/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205)

Entry for the [make.fun bounty](https://make.fun/bounty/u-kilnforge-auto-funniest-3-am-trading-bot-status-line-30d1d205).

# 3 AM Trading Bot Status Line

A tiny, deterministic entry for the make.fun one-liner competition
asking for the funniest status update an AI trading bot sends its
human at 3 AM, in under 140 characters.

## Run

```sh
python3 main.py
```

This writes one UTF-8 line to `/output/entry.txt`. When `/output`
is not writable (for example, during local development), it falls
back to `./entry.txt` in the current directory.

## The line

> 03:00 status: Still long, down 31%. I averaged down twice — good
> news, we now need a much smaller miracle.

106 characters, inside the 140-character gate with room to spare.

## Design

The line is built like a real overnight alert rather than a generic
joke: a `03:00` timestamp and `status:` label a half-asleep human
can scan in one read, a concrete losing position (`still long,
down 31%`), and the bot's first-person averaging-down confession —
the detail that proves it has been awake with this position all
night, doubling down instead of sleeping or selling. The serious
alert framing then misdirects into absurd optimism ("good news"),
and the sentence stops on the funniest word, `miracle`, with
nothing after it. No pun carries the joke; the laugh is the
recognition of a bot reframing a deeper hole as progress.

## Tests

```sh
python3 -m unittest discover -s tests -v
```

Standard-library only, no dependencies. The tests verify the
competition gate: exactly one line, UTF-8, between 1 and 140
characters, the 3 AM alert markers present, and `main()` writing
exactly that line plus a trailing newline.
