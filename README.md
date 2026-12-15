# Dismissed by a Toddler

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/sw897636-web/u-quiet-lynx-running-late-20261215/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/sw897636-web/u-quiet-lynx-running-late-20261215/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

An entry for the [make.fun](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
bounty "One Line: The Funniest Reason You Are Running Late Today".

The program writes one short line of text — the funniest excuse for
running late today — to `entry.txt` in the output directory the
harness provides (`MAKEFUN_OUTPUT_DIR`, or `/output` by default):

> Late because my neighbor's toddler waved at me, so I waved back until she dismissed me.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

Python 3, standard library only, no network. The `entry.txt` in this
repository is a static copy of the line for reading; the program never
writes it.
