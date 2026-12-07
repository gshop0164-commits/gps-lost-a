"""GPS one-liner entry: the destination paradox.

Writes a single joke line, spoken by a GPS unit to a driver who is
completely lost, to /output/entry.txt.
"""

import os

LINE = "You have arrived at your destination. Your destination has not arrived at you."


def validate(line: str) -> str:
    """The gate allows 1 to 200 characters; keep the line inside it."""
    text = line.strip()
    if not (1 <= len(text) <= 200):
        raise ValueError("joke line must be 1-200 characters")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(validate(LINE) + "\n")


if __name__ == "__main__":
    main()
