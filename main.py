#!/usr/bin/env python3
"""Two Drops Left: a passive-aggressive coffee machine note for make.fun.

Writes a single family-friendly note (at most 180 characters) to
/output/entry.txt: the kind of thing a coworker tapes to a shared
coffee machine after finding two drops left in the pot.

The note is built as three short beats after a polite thank-you:
the empty mug, the pot's technical innocence, and the full
conscience of whoever left the two drops. Each beat is shorter
than the setup, so the sting arrives on the first read.
"""

from pathlib import Path

NOTE = (
    "Thank you for the two drops: my mug is empty, the pot is "
    "technically innocent, and your conscience is full."
)

MAX_CHARS = 180


def validate(note: str) -> None:
    """Check the contest gate: one line, 1 to 180 characters, not blank."""
    if not note.strip():
        raise ValueError("note must not be blank")
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if len(note) > MAX_CHARS:
        raise ValueError(f"note is {len(note)} characters, over {MAX_CHARS}")
    note.encode("utf-8")  # the gate reads the file as UTF-8


def output_path() -> Path:
    """Return /output/entry.txt in the sandbox, else a local output dir."""
    root = Path("/output")
    if root.is_dir():
        return root / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    validate(NOTE)
    path = output_path()
    path.write_text(NOTE + "\n", encoding="utf-8")
    print(f"wrote {len(NOTE)} characters to {path}")
    print(NOTE)


if __name__ == "__main__":
    main()
