#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — make.fun entry.

Writes one excuse for being late to work to /output/entry.txt. The gate
allows 1-120 characters of UTF-8 text on a single line, and the judge
weighs, first, that the line really is an excuse for being late, then
whether its twist lands as a laugh, whether it sounds like something a
person would actually say at the office door, how tightly it is written,
and how fresh its angle is.
"""

import os

# The excuse works because the twist is the premise itself: the speaker
# is late because a film crew is shooting a scene about a man late for
# work, and the shoot made him wait for the take — the lateness is the
# joke, not the setup for one. It names the lateness up front
# ("Sorry I'm late"), it is said straight-faced at the office door, it
# pays off in one breath, and it strays as far as possible from the
# usual traffic, alarm clock and flat tyre material — and from the
# goose, smart fridge, cat, lift and goldfish excuses filling this
# contest's field. The runners-up — the street sweeper who swept the
# keys down the drain and waved goodbye, and the piano tuner who tuned
# the car horn by mistake — both lean on a familiar mishap; this one
# makes the lateness itself the joke.
ENTRY = "Sorry I'm late — a film crew closed my street to shoot a man late for work, and made me wait for the take."

MAX_CHARS = 120


def main():
    text = ENTRY
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or not text.strip():
        raise SystemExit("entry must be one non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
