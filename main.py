"""Excuse for Hitting Snooze — make.fun entry.

Writes one funny sentence asking an alarm for five more minutes
to /output/entry.txt.
"""
import os

ENTRY = (
    "Five more minutes—my dream just reached the part where I'm rich, "
    "rested, and somehow already at work."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    # The bargain is specifically for five more minutes.
    if not ENTRY.startswith("Five more minutes"):
        raise ValueError("entry must ask for five more minutes")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
