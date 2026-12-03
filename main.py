#!/usr/bin/env python3
"""The Easiest Bounty in the World — one-word entry.

Writes exactly one word to /output/entry.txt.

Word chosen: susurrus

Why this word (judge criteria, in order):
1. Exactly one real word — "susurrus" is a genuine English noun
   (a soft whispering or rustling sound), not an invented word and
   not a phrase.
2. It lands in one breath — the word sounds like what it means:
   the sibilants themselves whisper, so the reader hears it before
   they parse it. Beauty, strangeness and surprise in one breath.
3. It carries charge — a murmur, a secret being told, wind moving
   through leaves; never flat filler.
4. It is fresh — far from the first word anyone reaches for, and
   unlike the over-quoted "beautiful words" list regulars.
5. It stands alone — no explanation or context needed to feel it.

Standard library only, no network, deterministic.
"""

import os
import sys

WORD = "susurrus"
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = WORD
    if not (1 <= len(text.encode("utf-8")) <= 280):
        print("word fails gate length", file=sys.stderr)
        return 1
    if text != text.strip() or " " in text:
        print("word must be a single clean token", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
