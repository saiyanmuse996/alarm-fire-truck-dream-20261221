"""Funniest excuse for sleeping through your alarm: gate 1..140.

The brief explicitly warns off the dead phone and the broken alarm,
so the eight candidates all admitted the alarm worked. The winner
admits the most: the alarm went off, got absorbed into the dream
as a fire truck, and the sleeper heroically slept through the
emergency. The believable detail -- a real sound rewritten by a
dreaming brain -- is what makes the lie funny, and "heroically"
is the turn.

Runner-up was dreaming the whole morning routine and claiming to
already be at work. Good, but it is a claim; the fire truck is a
scene, and scenes beat claims in one line. Revision pass checked
the line against the 140 gate: 118 characters, no wasted words.
"""

import os
import sys

ENTRY = (
    "My alarm did go off — I just incorporated it into my dream as "
    "a fire truck and heroically slept through the emergency."
)
MAX_CHARS = 140


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1..{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must stay on exactly one line")
    if text != text.strip():
        raise SystemExit("entry must not carry stray whitespace")
    return text


def write_entry(text):
    for folder in ("/output", "output"):
        try:
            os.makedirs(folder, exist_ok=True)
            target = os.path.join(folder, "entry.txt")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(text + "\n")
            return target
        except OSError:
            continue
    raise SystemExit("no writable output folder found")


def main(argv=None):
    line = validate(ENTRY)
    path = write_entry(line)
    print(f"wrote {path}: {len(line)} of {MAX_CHARS} chars")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
