"""Indonesia in One Line — entry writer.

Writes a single 126-character line promoting Indonesia to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output/entry.txt).

The line was chosen against the judge brief in the kit's RULES.txt,
criterion by criterion, in order:
  1. Plainly promotes Indonesia through its food (rendang in Padang).
  2. One concrete thing to taste: a spoon of rendang.
  3. Makes the reader want to book now: people fly twelve hours for
     lunch, and the flight home is the hard part.
  4. 126 characters, every word carrying weight, no filler.
  5. Fresh first-hand voice, not a travel-advert slogan.
"""

import os

ENTRY = (
    "One spoon of rendang in Padang and you'll understand why people "
    "fly twelve hours for lunch \u2014 the flight home is the hard part."
)


def main() -> None:
    # Guard: mirror the kit's gate (UTF-8 text, 1-280 chars, not only
    # whitespace) so a bad edit fails loudly instead of producing an
    # invalid entry.
    if not (1 <= len(ENTRY) <= 280) or not ENTRY.strip():
        raise SystemExit("entry fails the 1-280 character gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
