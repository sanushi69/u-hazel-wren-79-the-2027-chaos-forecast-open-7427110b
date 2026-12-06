#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry 1.

Writes one forecast line (<=140 chars) to /output/entry.txt.
The line: a credit-score scene — the crisis traced to credit, with a
specific figure (40 points) and a quotable line a person would say.
"""

import os

FORECAST = (
    "In 2027 your credit score drops 40 points when you buy milk, "
    "and the bank texts: 'Congrats \u2014 you're subprime at the till now.'"
)


def main() -> None:
    # The sealed gate rejects anything over 140 characters, so fail loudly
    # here rather than submitting an invalid line.
    if not 1 <= len(FORECAST) <= 140:
        raise ValueError(f"forecast is {len(FORECAST)} chars, must be 1-140")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(FORECAST)
    print(f"chars: {len(FORECAST)}")


if __name__ == "__main__":
    main()
