"""Alarm clock excuse entry: writes the one-line excuse to /output/entry.txt.

Strategy (brainstormed angle): the clock didn't fail — it eloped with the
snooze button. One strong original idea, three short beats: eloped, happy,
you're late. First-person clock voice, twist lands on first read, and the
punch survives the 100-character cap (entry is 72 chars).
"""

import os

ENTRY = "I eloped with the snooze button. We're very happy now. You're very late."

assert 1 <= len(ENTRY) <= 100, f"entry must be 1-100 chars, got {len(ENTRY)}"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Verify the round-trip: what the grader reads must be exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY, "written entry does not match ENTRY"


if __name__ == "__main__":
    main()
