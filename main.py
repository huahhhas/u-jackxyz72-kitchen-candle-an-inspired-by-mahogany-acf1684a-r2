#!/usr/bin/env python3
"""Print an original inspired-by mahogany teakwood candle recipe.

Built only from the public notes named in the brief: rich mahogany,
black teakwood, dark oak and frosted lavender. This is my own blend,
not any brand's proprietary formula.
"""

import os

ENTRY = """Mahogany Teakwood kitchen candle — my inspired-by blend from public notes, not the proprietary formula.

One 240 ml heatproof jar, 75 mm wide. Weigh 200 g soy wax flakes and 20 g fragrance oil (10% of wax weight): 8 g rich mahogany, 6 g black teakwood, 4 g dark oak, 2 g frosted lavender. Wick: one pre-tabbed cotton wick for a 70-80 mm jar (CD-12/ECO 8).
1. Fix wick dead-centre; hold upright with a wick bar or skewers.
2. Melt wax in a pouring jug in simmering water to 75°C, never direct heat.
3. Off heat, cool to 65°C, add all 20 g fragrance, stir slowly 2 minutes so it binds evenly.
4. Pour at 55°C in one slow stream, 10 mm headspace; tap gently for bubbles; leave untouched.
5. Cool 24 h, trim wick to 5 mm, cure 10-14 days: woods deepen, lavender stays a cool top note.
First burn: let a full melt pool reach the edges (about 2-3 h) to avoid tunnelling.
Safety: heatproof surface, max 4 h burns, never unattended or near drafts, curtains, kids or pets; stop at 10 mm wax left.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
