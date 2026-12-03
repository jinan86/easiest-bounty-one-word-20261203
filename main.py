#!/usr/bin/env python3
"""One-word entry for "The Easiest Bounty in the World".

The program's whole job is to place a single chosen word into
/output/entry.txt, byte for byte, with nothing else in the file.

The word is "susurrus": a real English noun for a soft whispering
or rustling sound. It was picked because it meets the brief in a
way few other words do:

- It is one word, and a real one — not invented, not a phrase.
- Saying it takes a single breath, and the hiss of the s's makes
  the sound of the word echo its meaning.
- It has feeling in it: a murmur, a secret, wind through leaves.
- It is an uncommon pick, not one of the usual pretty-word lists.
- It needs no context to land; the word stands on its own.

The script uses only the standard library, talks to no network,
and always produces the same output.
"""

import os
import sys

ENTRY_WORD = "susurrus"
DESTINATION = "/output/entry.txt"


def _check_word(word):
    """Refuse anything that is not a single clean word."""
    if not word:
        return "entry word is empty"
    if word != word.strip():
        return "entry word has surrounding whitespace"
    if any(ch.isspace() for ch in word):
        return "entry word must not contain whitespace"
    if not (1 <= len(word.encode("utf-8")) <= 280):
        return "entry word is outside the length gate"
    return None


def main():
    problem = _check_word(ENTRY_WORD)
    if problem is not None:
        print("error:", problem, file=sys.stderr)
        return 1

    folder = os.path.dirname(DESTINATION)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_WORD)

    # Read the file back and refuse to claim success unless it
    # contains exactly the word and nothing else.
    with open(DESTINATION, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY_WORD:
        print("error: output does not match entry word", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
