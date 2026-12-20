#!/usr/bin/env python3
"""Write the one-line contest entry to /output/entry.txt."""

from pathlib import Path


def main() -> None:
    entry = "I didn't forget your birthday; I respected its privacy and let it celebrate alone, like an introvert."
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(entry + "\n", encoding="utf-8")
    print(f"wrote {destination}")


if __name__ == "__main__":
    main()
