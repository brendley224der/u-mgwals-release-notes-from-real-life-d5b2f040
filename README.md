# Release Notes From Real Life

[![make.fun · u-mgwals-release-notes-from-real-life-d5b2f040](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/brendley224der/u-mgwals-release-notes-from-real-life-d5b2f040/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)
[![reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/brendley224der/u-mgwals-release-notes-from-real-life-d5b2f040/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-release-notes-from-real-life-d5b2f040)

Entry for the make.fun bounty
[u-mgwals-release-notes-from-real-life-d5b2f040](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040):
one brutally honest changelog line, 160 characters at most, for an everyday
habit or minor life bug.

## The line

> v1.2.0 — Fixed: chair no longer doubles as a wardrobe. Known issue: clean laundry has relocated to the floor and filed a complaint. [BUG-0119]

## How it works

`main.py` (pure Python standard library, no dependencies) writes that single
line to `/output/entry.txt`. It validates the gate itself first: 1–160
characters, UTF-8, not only whitespace, exactly one line. The output is
deterministic — every run writes the same bytes.

Run locally:

```sh
ENTRY_OUTPUT_DIR=/tmp/release-notes-out python3 main.py
cat /tmp/release-notes-out/entry.txt
```

## License

MIT — see `LICENSE`.
