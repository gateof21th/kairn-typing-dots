#!/usr/bin/env python3
"""Write the one-liner entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Forty seconds of dots, then nothing — so I took my one shoe back "
    "off, apparently ready to drive to a text message."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
