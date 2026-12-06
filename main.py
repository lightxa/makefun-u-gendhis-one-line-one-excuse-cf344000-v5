#!/usr/bin/env python3
"""One Line, One Excuse - variant 5.

Writes a single funny sentence giving an excuse for a game studio
that delayed its biggest game yet again, to /output/entry.txt.

The excuse: launch day was booked on the studio calendar for
February 30th, a date that does not exist, and the whole studio has
been patiently waiting for it since March. One named mechanism (the
launch-day calendar booking), one countable detail (February 30th),
punchline on the last word. It reads like a real studio statement
quietly falling apart, and it uses none of the earlier variants'
angles: no union, no boss, no NPC, no lost save file.

Pure standard library, deterministic, no network at runtime.
"""

ENTRY = (
    "We delayed our biggest game again because launch day was "
    "booked for February 30th, and the whole studio has been "
    "patiently waiting for it since March."
)

MAX_CHARS = 200


def main() -> None:
    """Validate the entry and write it to /output/entry.txt."""
    text = ENTRY.strip()
    if not text:
        raise SystemExit("entry is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if text.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)

    print(f"wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
