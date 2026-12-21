"""One excuse, muttered by somebody who is still half asleep.

This is a rewrite. The first version folded the alarm into a dream
about a fire truck; it was retired so the entry could be rebuilt in
one sitting, and the replacement had to beat it, not echo it. Six
fresh candidates were drafted (drafts-rewrite.txt in the build
folder): an alarm mistaken for applause, a custody battle with the
bed, five alarms slept through consistently, a situationship with
the snooze button, two punctual people on different schedules, and
a crime the sleeper cannot remember committing.

The crime won. Waking to find the alarm already silenced, with no
memory of touching it, is the most shared experience on the list:
the evidence is right there and the suspect is you. "Expert
precision" is the tell -- half asleep, he was somehow brilliant at
exactly the wrong thing. One hundred fifteen characters, gate 140.
"""

from pathlib import Path
import sys

GATE = 140
LINE = (
    "Apparently I woke up, silenced the alarm with expert "
    "precision, and went back to sleep with no memory of the crime."
)


def check_gate(text):
    """Refuse anything the gate would refuse, before writing."""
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
