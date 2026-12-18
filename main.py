"""Entry for Cat's Out-of-Office.

First real draft: the cat treats the vacationing human's keyboard
as a bed and routes urgent mail to the treat bag. Gate: one short
line, at most 200 characters. Writes /output/entry.txt.
"""

import os

MAX_CHARS = 200
ENTRY = (
    "Out of office: my human is on vacation, so I am asleep on "
    "their keyboard until Friday; for urgent matters, shake the "
    "treat bag and wait."
)


def build_entry() -> str:
    """Return the cat auto-reply, deadpan and in one breath."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: one line, at most 200 characters."""
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert "treat bag" in entry, "entry must route urgency to treats"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
