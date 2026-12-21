"""A negotiated settlement with the alarm clock.

Swap note (2026-12-22, before the 09:05 CST deadline): the checked
entry blamed a memory lapse -- funny, but a crowded gag. The blind
round scored this replacement three points higher, so it takes over.
The sleeper is not innocent and the alarm is not broken; the two of
them reached terms, moved the deadline half an hour, and agreed the
whole arrangement stays between them. Ninety-one characters, well
inside the 140-character gate, so the punchline lands fast.
"""

import sys
from pathlib import Path

GATE = 140
EXCUSE = (
    "My alarm went off at seven. I negotiated. "
    "It now goes off at seven-thirty and tells no one."
)


def validate(text):
    """Mirror the sealed gate locally so a bad line never ships."""
    if not text or not text.strip():
        raise SystemExit("blank excuse")
    if len(text) > GATE:
        raise SystemExit(f"{len(text)} chars exceeds the {GATE} gate")
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must be a single line")
    if text != text.strip():
        raise SystemExit("excuse has stray surrounding whitespace")
    if not text.isascii():
        raise SystemExit("excuse stays plain ASCII for the judge")
    return text


def write_entry(text):
    """Drop entry.txt in /output, falling back to ./output locally."""
    last_error = None
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError as error:  # try the next location
            last_error = error
    raise SystemExit(f"no writable output folder: {last_error}")


def main():
    line = validate(EXCUSE)
    destination = write_entry(line)
    print(f"{destination}: {len(line)}/{GATE} chars")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
