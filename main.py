#!/usr/bin/env python3
"""One-Line Memecoin Pitch — DaylightSavingCoin.

Writes the single-sentence pitch to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "DaylightSavingCoin: the only savings account that steals an hour "
    "from your Sunday and pays it back at 4% APY."
)


def main() -> None:
    # Gate in RULES.txt: UTF-8 text, 1 to 160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
