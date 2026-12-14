"""Your Wallet's One-Line Yelp Review of Your Spending (make.fun).

Writes a single Yelp-style review, in the voice of a tired wallet
rating its owner, to /output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so
every run produces byte-identical output.
"""

import os

ENTRY = (
    "1 star, would not be owned again: he taps his phone for $9 lattes, "
    "summons me only when it dies, then raids my emergency $20 for "
    "2 a.m. tacos and a meditation app untouched since March."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, gate is 1-199"
    assert ENTRY.strip(), "entry must not be whitespace only"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
