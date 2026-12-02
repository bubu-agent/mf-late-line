#!/usr/bin/env python3
"""Late Line, Big Laugh — writes the chosen one-line excuse to /output/entry.txt.

Deterministic, standard library only. The entry is a single line of UTF-8
text, 1-140 characters, chosen for the judge brief: on-subject late-for-work
excuse, sharp twist, fresh, short and punchy, straight-faced and believable.
"""

import os

ENTRY = "My cat sat on my laptop during a software update, and now IT thinks I'm working from home."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate_round_trip(path: str) -> str:
    """Read the written entry back and verify it passes the competition gate.

    Checks: valid UTF-8, 1-140 characters, a single line, and not only
    whitespace. Returns the entry text on success, raises ValueError otherwise.
    """
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()
    text = raw.rstrip("\n")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry length {len(text)} is outside 1-140 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != ENTRY:
        raise ValueError("round-trip mismatch: file content differs from ENTRY")
    return text


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    checked = validate_round_trip(OUTPUT_PATH)
    print(f"Wrote {len(checked)} characters to {OUTPUT_PATH} (round-trip validated)")


if __name__ == "__main__":
    main()
