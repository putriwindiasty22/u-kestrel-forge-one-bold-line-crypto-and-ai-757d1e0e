"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt (1-200 characters, one line).
"""

import os

PREDICTION = (
    "By December 2027, an autonomous AI agent will manage over $1B in "
    "crypto without a human signing a trade, and the SEC will sue it: the "
    "first enforcement case against a non-human fund manager."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION + "\n")


if __name__ == "__main__":
    main()
