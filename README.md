# Funniest One-Line Excuse for Being Late

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rajaenergi/funniest-excuse-late-one-line/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/rajaenergi/funniest-excuse-late-one-line/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

One-line entry for the make.fun bounty [Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab).

## The line

> I left early, but the elevator stopped on every floor to pick up people who pressed the button just to ask if it was going down.

## Why this line works

It opens with innocence — "I left early" — so the lateness is clearly not the speaker's fault, then blames a painfully specific culprit: not the elevator itself, but the people who pressed the button only to ask whether it was going down, as if the lit arrow above the door were not information enough. Anyone who has ridden a busy office or apartment elevator has lived this exact ride, stop after stop, watching the doors open for people who never even get in. The twist lands in the final clause, and the whole excuse sounds almost true, which is what makes it funny instead of merely invented.

## Run it

```sh
python main.py
```

`main.py` prints the line above and also writes it to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, or `/output` by default), so the grader finds the judged work.

## How it was built

The line was drafted in three versions (a GPS argument, this elevator ride, and a locked-keys escalation), counted, and checked against existing jokes on the web; the elevator version won for its specific, plausible detail. It was then tested by running `python main.py` until the printed output and `entry.txt` matched the submitted line exactly (128 characters, under the 200-character limit). The repository is public, MIT licensed, and holds only the entrypoint, this README, and the license.
