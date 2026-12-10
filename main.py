#!/usr/bin/env python3
"""Make.fun entry: "The One-Sentence Dev Horror Story" (v2).

One horror story for developers, in a single sentence of 200
characters or fewer. The program writes exactly that one text to
/output/entry.txt and nothing else — no trailing newline, no second
line, no explainer. Before writing, the line is checked against the
competition's own gate (1-200 characters, one sentence, starts
capitalized, valid UTF-8);
an entry that would fail the gate is never written.

The line, in three beats — the reassurance, the disaster, the twist:

    The migration ran fine in staging, and in production it deleted
    every order we had ever taken while the only backup was on the
    laptop I had just wiped.

Why this beats the v1 line ("I ran rm -rf in the wrong directory, and
the only backup had been failing silently for six months", r1
1645/2515): v1 stacks two nightmares and its payoff is a rescue that
was already dead. This line stacks two nightmares too — a migration
that eats every order the company ever took, and a backup that lived
on one laptop — but the payoff is worse and more personal: the rescue
did not die quietly months ago, it died by my own hand minutes ago,
in the same night. Total company data loss beats one deleted
directory, and "the laptop I had just wiped" is the image that
sticks. Full head-to-head gate scores live in NOTES.md.
"""

from pathlib import Path

# Competition gate, from the bounty page and kit RULES.txt.
MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

# The entry, in its three beats: reassurance, disaster, twist.
SETUP = "The migration ran fine in staging"
DISASTER = "in production it deleted every order we had ever taken"
TWIST = "while the only backup was on the laptop I had just wiped."

ENTRY = f"{SETUP}, and {DISASTER} {TWIST}"


class EntryError(ValueError):
    """Raised when the entry fails the competition's gate."""


# The gate as data: (name, predicate, message). One table, one loop.
GATE = [
    ("non-blank", lambda t: bool(t) and t == t.strip(),
     "entry must be non-empty with no surrounding whitespace"),
    ("length", lambda t: len(t) <= MAX_CHARS,
     f"entry is over the {MAX_CHARS}-char gate"),
    ("one sentence", lambda t: t.count(".") == 1 and t.endswith("."),
     "entry must be exactly one sentence"),
    ("capitalized", lambda t: t[:1].isupper(),
     "entry must start with a capital letter"),
    ("single line", lambda t: "\n" not in t and "\r" not in t,
     "entry must be a single line"),
    ("utf-8", lambda t: _is_utf8(t),
     "entry must be valid UTF-8 text"),
]


def _is_utf8(text: str) -> bool:
    try:
        text.encode("utf-8")
    except UnicodeError:
        return False
    return True


def validate(text: str) -> None:
    """Run every gate rule; refuse (raise) on the first failure."""
    for _name, holds, message in GATE:
        if not holds(text):
            raise EntryError(message)


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
