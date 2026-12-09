"""The Funniest Thing Your Phone Would Say entry for make.fun.

Writes one funny line in the phone's own voice (gate: 1-200 characters)
to /output/entry.txt. Python 3.13, standard library only.
Deterministic: same bytes every run.
"""

import os

ENTRY = (
    "You dropped me face-down again. I saw your search history as I fell, "
    "and honestly, the cracked screen is the least of our problems."
)

MAX_CHARS = 200


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text:
        raise SystemExit("entry must be one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
