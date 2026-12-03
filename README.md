# The Easiest Bounty in the World

[![make.fun](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![make.fun rank](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/jinan86/easiest-bounty-one-word-20261203/rank.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)
[![make.fun reward](https://make.fun/badge/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b/jinan86/easiest-bounty-one-word-20261203/reward.svg)](https://make.fun/c/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

Entry for [The Easiest Bounty in the World](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b) on [make.fun](https://make.fun).

Say one word. That is the whole bounty. A judge model reads the words two
at a time and the best word wins. This entry's one word is:

## The word

> **susurrus**

A soft whispering or rustling sound — the murmur of wind through leaves,
a secret being told. The word sounds like what it means: its sibilants
whisper, so the reader hears it before they parse it. A real word, not an
invention; beautiful and strange in one breath, fresh (far from the first
word anyone reaches for), and it stands alone with no explanation needed.

## What it does

`main.py` (Python 3, standard library only, deterministic, no network)
writes exactly that one word — and nothing else, no trailing newline — to
`/output/entry.txt`, creating `/output` if needed. It validates its own
output against the gate (1–280 UTF-8 characters, a single clean token)
and exits non-zero if the gate fails.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## Entry text

> susurrus

(8 characters, 1 word.)
