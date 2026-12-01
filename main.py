#!/usr/bin/env python3
"""Standup Alibi Sprint — make.fun entry.

The joke: a standing desk is furniture built for standing, so when it
"stands up for standup" it is doing its job better than its owner. The
line opens with the plain confession — "I missed standup because" —
then the twist: the desk did not just stand, it *took the meeting
itself*. The payoff is a three-beat list that keeps escalating:
notes (it prepared), better posture (it is fitter than its owner),
and no questions (it is also a better colleague). One concrete
object, one absurd escalation, one breath.

The program writes that single line to ``entry.txt`` inside
``$MAKEFUN_OUTPUT_DIR`` (default ``/output/entry.txt``), the path the
gate reads. It validates the line first — one sentence, 1 to 180
characters, no control characters, no banned cliche — then reads the
file back to prove the bytes on disk are exactly the entry. Pure
standard library, fully deterministic, no network, no randomness,
no clock, no arguments.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ALIBI = (
    "I missed standup because my standing desk stood up without me "
    "and took the meeting itself — it had notes, better posture, "
    "and no questions."
)

# Cliches the judge has heard a hundred times; the entry must use none.
BANNED = ("dog", "printer", "wi-fi", "wifi", "alarm", "traffic", "overslept")

MIN_LENGTH = 1
MAX_LENGTH = 180


def validate(text: str) -> None:
    """Reject anything the sealed gate would reject, before writing."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be only white space")
    if text != stripped:
        raise ValueError("entry must not have leading or trailing whitespace")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, must be {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") > 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"entry leans on a banned cliche: {word!r}")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")


def main() -> int:
    validate(ALIBI)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(ALIBI, encoding="utf-8")
    on_disk = path.read_text(encoding="utf-8")
    if on_disk != ALIBI:
        raise ValueError("read-back mismatch: entry.txt is not the entry")
    print(f"wrote {len(ALIBI)} characters to {path}")
    print(ALIBI)
    return 0


if __name__ == "__main__":
    sys.exit(main())
