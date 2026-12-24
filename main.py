#!/usr/bin/env python3
"""Deliver one punchy excuse for being late to work to the judge.

The excuse: the narrator was not late at all, but trapped in a meeting
with their own snooze button, which kept rescheduling in the exact
corporate dialect every office worker knows -- "let's circle back" --
on the snooze button's own nine-minute cadence. One line, spoken in
one breath at the boss's desk, which is exactly what the brief asks
for: a complete excuse, a twist, and the everyday workplace setting
doing the heavy lifting.
"""

from pathlib import Path

EXCUSE = (
    "I wasn't late \u2014 I was in a meeting with my snooze button, "
    "and it kept saying 'let's circle back in nine minutes.'"
)
DESTINATION = Path("/output/entry.txt")


MIN_CHARS = 1  # the gate's floor: real text, never only white space
MAX_CHARS = 140  # the gate's ceiling for the one-line excuse


def validate(excuse: str) -> None:
    """Hold the line to the gate before it ever reaches the judge."""
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("the excuse must be exactly one line")
    if not MIN_CHARS <= len(excuse) <= MAX_CHARS:
        raise ValueError(
            f"the excuse is {len(excuse)} characters, "
            f"the gate allows {MIN_CHARS} to {MAX_CHARS}"
        )
    if not excuse.strip():
        raise ValueError("the excuse is only white space")
    if excuse != excuse.strip():
        raise ValueError("the excuse carries stray edge white space")


def main() -> int:
    validate(EXCUSE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(EXCUSE + "\n", encoding="utf-8")
    landed = DESTINATION.read_text(encoding="utf-8").rstrip("\n")
    if landed != EXCUSE:
        raise ValueError("the copy on disk differs from the excuse")
    print(f"wrote {DESTINATION} ({len(EXCUSE)} chars): {EXCUSE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
