#!/usr/bin/env python3
"""Kitchen Candle entry: writes the recipe text to /output/entry.txt."""
import os

ENTRY = (
    "Mahogany Teakwood-inspired kitchen candle (my own blend from the public "
    "notes only), fills one 220 g tin.\n"
    "Weigh: 200 g soy-coconut wax flakes; fragrance 20 g total (10% load) - "
    "mahogany fragrance oil 7 g, black teakwood 6 g, dark oak 4 g, frosted "
    "lavender 3 g; one cotton wick sized for a 75 mm jar (about 1 g, CD-14 or "
    "similar), stuck centered with a wick sticker.\n"
    "1) Melt the wax in a double boiler to 80 C, stirring; never pass 85 C.\n"
    "2) Off the heat, cool to 70 C, add the 20 g fragrance blend and stir "
    "slowly for 2 minutes so it binds without whipping in air.\n"
    "3) At 60 C pour slowly down the wick into the warmed tin, tap the sides "
    "to release bubbles, and center the wick with a clothespin.\n"
    "4) Cool undisturbed 24 hours, trim the wick to 6 mm, then cure 7 days "
    "before the first burn for full scent throw.\n"
    "Safety: burn on a heatproof surface for at most 4 hours at a time, "
    "trim the wick to 6 mm before every burn, never leave it unattended, and stop when 10 mm of wax remains."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
