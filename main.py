"""Entry for: The Funniest One-Line Excuse for Being Late to Work

Writes the one-line entry to /output/entry.txt (117 of at most 140 characters).
Falls back to ./output/entry.txt only where /output cannot be created (local runs).
"""

import os

ENTRY = (
    "Sorry I'm late — the office elevator stopped at every floor; "
    "my motivation got off on three and took the stairs down."
)

def validate_entry(entry):
    """Fail loudly if the entry would break the one-line / 140-char gate."""
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if entry.strip() != entry:
        raise ValueError("entry must not have leading/trailing whitespace")
    bad = [c for c in entry if c in "\n\r\t" or ord(c) < 0x20 or ord(c) == 0x7F]
    if bad:
        raise ValueError(f"entry must be one printable line, found {bad!r}")
    # Sanity: UTF-8 bytes can exceed the char count (e.g. an em dash is
    # 3 bytes) but never exceed 4 bytes per character.
    nbytes = len(entry.encode("utf-8"))
    if not len(entry) <= nbytes <= 4 * len(entry):
        raise ValueError(f"implausible UTF-8 length: {nbytes} bytes")


validate_entry(ENTRY)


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
