#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line (1-160 characters) to /output/entry.txt, spoken by the
fridge light: the leftover lasagna, the whispered excuse, toast for the
husband at breakfast, and the dog taking the blame.
"""

import os
from pathlib import Path

ENTRY = (
    "\u201cI was saving it for lunch,\u201d you whispered, eating the "
    "leftover lasagna. Your husband gets toast for breakfast. "
    "The dog gets blamed for the missing slice."
)

MAX_CHARS = 160


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("Character count must be between 1 and 160.")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be exactly one line.")
    for beat in ("leftover lasagna", "saving it for lunch",
                 "toast for breakfast", "dog gets blamed"):
        if beat not in entry:
            raise ValueError(f"Entry lost a required beat: {beat}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # No trailing newline: the gate counts the entry text alone.
    output_path.write_text(ENTRY, encoding="utf-8", newline="")

    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY or len(written) != len(ENTRY):
        raise RuntimeError("Read-back verification failed.")
    print(output_path)


if __name__ == "__main__":
    main()
