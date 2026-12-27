#!/usr/bin/env python3
"""Two Drops Left: a passive-aggressive coffee machine note.

Writes one family-friendly line (at most 180 characters) to
/output/entry.txt, as the bounty gate requires. The note is
assembled from three beats so the joke's shape stays explicit:

  1. the polite address -- a thank-you, because the note is
     taped up in public and must stay impeccably courteous;
  2. the evidence -- two drops, not a serving;
  3. the sting -- a signed confession that the culprit knew
     the pot was empty, which is the part every coworker
     recognises.

No randomness, no network, no dependencies: the same bytes
come out on every run.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 180

# Beat 1: courtesy first. "Dear colleague" is the voice of a
# note taped above the pot, and the thanks sets up the turn.
ADDRESS = "Dear colleague, thank you for leaving two drops:"

# Beat 2: the measurement. The drops fail as a serving.
EVIDENCE = "not a serving,"

# Beat 3: the verdict. They succeed as a signed confession
# of knowledge -- the polite accusation the line exists for.
STING = "just a signed confession that you knew the pot was empty."


def build_note() -> str:
    """Join the three beats into the single taped-up line."""
    return " ".join((ADDRESS, EVIDENCE, STING))


def check_note(note: str) -> None:
    """Refuse to write anything the gate or judge would reject."""
    problems = []
    if not note.strip():
        problems.append("note is empty")
    if "\n" in note or "\r" in note:
        problems.append("note must be a single line")
    # The gate counts the file, so leave room for the newline.
    if len(note) + 1 > MAX_CHARS:
        problems.append(
            f"note is {len(note) + 1} characters with newline, "
            f"over the {MAX_CHARS} limit"
        )
    if note != note.strip():
        problems.append("note has leading or trailing space")
    if "  " in note:
        problems.append("note has a double space")
    if "two drops" not in note:
        problems.append("the two drops must be named")
    if "thank you" not in note:
        problems.append("the polite thank-you must stay")
    if "signed confession" not in note:
        problems.append("the signed-confession sting must stay")
    if not note.endswith("empty."):
        problems.append("the sting must land last, on 'empty.'")
    if problems:
        raise ValueError("; ".join(problems))


def output_path() -> Path:
    """Where the entry goes: /output, or MAKEFUN_OUTPUT_DIR."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    directory = Path(override) if override else Path("/output")
    return directory / "entry.txt"


def main() -> int:
    note = build_note()
    check_note(note)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(note + "\n", encoding="utf-8")
    print(note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
