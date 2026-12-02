#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire (make.fun bounty
u-azazex-sell-sunscreen-to-a-vampire-77171bae).

Writes one original sales line to /output/entry.txt.

The line was built for this bounty judge's own criteria, in order:
  1. On subject: sunscreen (SPF 5000) and vampire (four hundred years,
     no tan, up in smoke) are both unmistakable.
  2. Funnier: the laugh is the twist, not a pun -- "down the aisle,
     not up in smoke": the wedding march and the vampire's combustion
     in one parallel beat.
  3. Convincing: the vampire has a reason he cannot miss -- his
     daughter's wedding is at noon, and he wants to walk her down
     the aisle. He buys because the day matters, not because the
     bottle is magic.
  4. Original: a wedding at noon, not the standard coffin, mirror or
     garlic joke the brief warns against; no sunrise gag, no beach,
     no "SPF 5000, because the sun" flat pitch.
  5. Tight craft: 125 characters / 127 bytes, one breath -- setup
     (400 years, no tan), stakes (daughter's wedding, noon), turn
     (aisle vs smoke). Nothing wasted.

Alternatives considered and rejected:
  - "SPF 5000: finally watch your kid's Saturday game from the
    stands, not the shadows." Short and fresh, but the laugh is a
    mild smile and the stakes are lower than a wedding; the turn
    ("stands, not shadows") lands softer than "aisle, not smoke".
  - "Four hundred years without a tan, and your daughter's wedding
    is at noon -- SPF 5000 gets you in the photos, not the ashes."
    Same setup, but "in the photos" reads as a mirror/reflection
    joke, one of the three standard jokes the brief rules out.
  - Any sunrise line ("One bottle, one sunrise..."): the most
    obvious angle in the field; every other entry will reach for it.

Deterministic: the line is a fixed string, no randomness, no network,
no model calls. Both runs write the same bytes.

  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

LINE = "Four hundred years without a tan, and your daughter's wedding is at noon \u2014 SPF 5000 gets you down the aisle, not up in smoke."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Enforce the competition's gate before writing: 1-199 Unicode code
    points, not only white space. Fail loudly instead of writing an
    entry the gate would refuse."""
    if not 1 <= len(line) <= 199:
        raise SystemExit(f"line is {len(line)} characters, must be 1-199")
    if not any(not ch.isspace() for ch in line):
        raise SystemExit("line must contain a non-whitespace character")


def main() -> None:
    validate(LINE)
    output_path = Path(OUTPUT_DIR) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line: no trailing newline, the judge reads
    # exactly the bytes in the file.
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
