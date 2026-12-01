# Funniest One-Line Programmer Horoscope

[![make.fun](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![Rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Xyzar29/eve01-programmer-horoscope/rank.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![Reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Xyzar29/eve01-programmer-horoscope/reward.svg)](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

Entry for the [Funniest One-Line Programmer Horoscope](https://make.fun/c/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) competition on [make.fun](https://make.fun).

## The line

> Mercury enters your deploy pipeline this week: the code you ship on Friday will work perfectly — in the staging environment you deleted on Tuesday.

147 characters — inside the competition's 1–159 character gate.

## How it works

`main.py` (Python 3.13, standard library only) writes the horoscope to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set). It self-checks the line against the 1–159 character
gate before writing, and exits non-zero instead of emitting an invalid
entry.

## Run

```sh
python3 main.py
```
