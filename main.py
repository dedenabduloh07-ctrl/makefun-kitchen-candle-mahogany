"""Kitchen Candle — an inspired-by Mahogany Teakwood recipe for the judge.

Writes one DIY scented-candle recipe (gate: UTF-8, 1-1000 characters) to
/output/entry.txt. The blend is original, built only from the public notes
(rich mahogany, black teakwood, dark oak, frosted lavender), with weighable
amounts in grams, first-timer steps, a curing time, and a burn-safety note.
"""

import os

RECIPE = """Mahogany Teakwood, inspired-by kitchen candle (an original blend from the public notes only, not the proprietary formula)
Makes one 200 g candle in a 240 ml heat-safe jar.
You need: 180 g soy-coconut wax; 20 g fragrance oils total (10% load) — 8 g mahogany, 6 g black teakwood, 4 g dark oak, 2 g frosted lavender; one cotton wick for a 70 mm jar (about 1.2 g), a wick sticker, thermometer and pouring jug.
1. Stick the wick dead-centre and warm the jar so the wax sets smooth.
2. Melt the wax in a bain-marie to 75°C; never use direct heat.
3. Off the heat, cool to 65°C, add all the fragrance and stir a full 2 minutes so it binds.
4. Pour slowly at 58-60°C in one steady stream, then centre the wick with a peg across the rim.
5. Cool undisturbed 24 hours, trim the wick to 5 mm, and cure 7 days before lighting — the woods deepen and the lavender turns frosty-soft.
Safety: burn on a heat-proof surface, never leave it lit unattended, and stop when 1 cm of wax remains."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
