#!/usr/bin/env python3
"""Kitchen candle inspired by Mahogany Teakwood's public notes.

The recipe below is an original blend worked out from those four
published notes alone -- rich mahogany, black teakwood, dark oak and
frosted lavender -- not the proprietary formula. It is sized so a
first-timer can weigh everything on a kitchen scale: 200 g of soy wax
carries 20 g of fragrance oil, a 10% load, split 8/6/4/2 g across
the notes so the mahogany leads, the teakwood and oak give the dry
woody body, and the lavender is only a frosted lift on top. One
cotton wick sized for a 70-80 mm jar, melt/mix/pour temperatures in
order (75/65/55°C), a 10-14 day cure, and a burn-safety note.
The entry text itself is 994 characters, inside the 1-1000 gate.
"""
import os

RECIPE = """Mahogany Teakwood, inspired-by kitchen candle (my own blend from public notes, not the proprietary formula)

One 240 ml heatproof jar, 75 mm wide. Weigh: 200 g soy wax flakes; 20 g fragrance oil (10% load) — 8 g rich mahogany, 6 g black teakwood, 4 g dark oak, 2 g frosted lavender; one pre-tabbed cotton wick for a 70-80 mm jar (CD-12/ECO 8).
1. Stick wick dead-centre in the clean, dry jar; hold upright with a wick bar or skewers.
2. Melt wax in a pouring jug in a pan of simmering water to 75°C, never over direct heat.
3. Off heat, cool to 65°C, add all 20 g fragrance, stir slowly 2 full minutes so it binds instead of sweating out.
4. Pour at 55°C in one slow stream, 10 mm headspace; tap gently for bubbles; don't move while setting.
5. Cool undisturbed 24 h, trim wick to 5 mm, cure 10-14 days before first burn: the woods deepen, lavender frost settles on top.
Safety: heatproof surface, max 4 h burns, never unattended or near drafts, curtains, kids or pets; stop at 10 mm wax left.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(RECIPE)


if __name__ == "__main__":
    main()
