"""One inspired-by kitchen candle recipe, under 1000 characters."""

import os

ENTRY = """MAHOGANY TEAKWOOD, INSPIRED-BY KITCHEN CANDLE (original blend)
Makes one 200 g candle in a heatproof jar, about 7 cm across.

Weigh: 182 g soy wax flakes; 18 g fragrance oil (about 10% load) split
7.2 g mahogany, 5.4 g black teakwood, 3.6 g dark oak, 1.8 g frosted
lavender; one cotton wick sized for a 7 cm jar (CD-12), stickered centred.
182 + 18 = 200 g total fill.

1. Melt wax in a jug set over simmering water until it reaches 75 C.
2. Off the heat, cool to 65 C, add fragrance, stir 2 full minutes.
3. Pour slowly at 57 C; tap the jar gently, keep the wick centred.
4. Cool undisturbed 24 hours, trim wick to 5 mm, then cure 7 days
   before the first burn so the woods and lavender settle together.

Burn safety: never leave a lit candle unattended; burn on a heatproof
surface away from drafts, and stop when 1 cm of wax remains.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
