#!/usr/bin/env python3
"""Cat's out-of-office auto-reply entry."""

import os

ENTRY = (
    "Out of office: my human is on vacation, I now control the treat jar, "
    "and your email will be answered after I've sat on it through my sunbeam shift."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
