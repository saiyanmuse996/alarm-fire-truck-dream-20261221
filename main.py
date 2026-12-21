"""One excuse for sleeping through the alarm, negotiated not ignored.

Iteration note (2026-12-21 blind round): the checked entry leaned on
the no-memory-of-the-crime gag, which is polished but well worn. This
replacement keeps the sleeper guilty and gives the alarm a personality:
it was not defeated, it was bargained with, and it agreed to keep the
secret. Ninety-one characters against a 140 gate, so the joke arrives
before the reader has time to brace for it.
"""

from pathlib import Path
import sys

GATE = 140
LINE = (
    "My alarm went off at seven. I negotiated. "
    "It now goes off at seven-thirty and tells no one."
)


def check_gate(text):
    """Refuse anything the sealed gate would refuse, before writing."""
    if not text.strip():
        raise SystemExit("the excuse cannot be blank")
    if len(text) > GATE:
        raise SystemExit(f"{len(text)} chars breaks the {GATE} gate")
    if text.splitlines() != [text]:
        raise SystemExit("the excuse must fit on one line")
    if text != text.strip():
        raise SystemExit("no stray whitespace around the excuse")
    return text


def deliver(text):
    """Write entry.txt wherever the harness expects to find it."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("nowhere writable to leave the excuse")


def run():
    excuse = check_gate(LINE)
    where = deliver(excuse)
    print(f"{where}: {len(excuse)}/{GATE} chars")
    print(excuse)
    return 0


if __name__ == "__main__":
    sys.exit(run())
