"""Entry for: The Funniest One-Line Excuse for Being Late to Work

Writes the one-line entry to /output/entry.txt (117 of at most 140 characters).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

ENTRY = (
    "Sorry I'm late — the office elevator stopped at every floor; "
    "my motivation got off on three and took the stairs down."
)

assert 1 <= len(ENTRY) <= 140, len(ENTRY)
assert "\n" not in ENTRY and ENTRY.strip() == ENTRY


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
