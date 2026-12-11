# Restart Required: The Honest Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/Fawulana/u-bryanphan-restart-required-to-update-the-honest-one-38780de7-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/Fawulana/u-bryanphan-restart-required-to-update-the-honest-one-38780de7-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

A one-line entry for the "Restart Required to Update: The Honest One-Line
Popup" bounty: the brutally honest restart notification, written in the
popup's own voice.

## The line's angle

Instead of restating "updates are annoying" or leaning on a snooze-button
joke, the popup confesses. It admits it stayed quiet all lunch — when a
restart would have cost nothing — and deliberately chose the worst possible
second: the 40th tab has become an expiring checkout, the document says
Unsaved, and the one-time passcode is down to 0:19. Three concrete,
simultaneous mid-work disasters make the timing sting, and the line closes
with the honest version of the choice every such popup actually offers:
`[Restart now] [Also restart now]`.

The line is 183 characters, a single plain-text line, comfortably under the
199-character cap.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. If `/output` is not writable,
it falls back to `./output/entry.txt`. The program is deterministic,
offline, and uses only the Python standard library; `main.py` also asserts
at import time that the line is 1–199 characters and contains no newline.

## How to verify

```sh
python3 main.py && cat output/entry.txt   # or /output/entry.txt where writable
python3 -c "s=open('output/entry.txt').read().rstrip('\n'); print(len(s), s.count(chr(10)) == 0)"
```

Running it twice produces byte-identical output.
