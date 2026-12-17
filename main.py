#!/usr/bin/env python3
"""Kitchen Candle entry: Fridge & Bin Reset recipe writer.

Writes the 894-character recipe to /output/entry.txt when /output
exists, otherwise to ./entry.txt, then prints it with its length.
"""

import os

ENTRY_TEXT = """Fridge & Bin Reset — an original inspired-by blend from Mahogany Teakwood's public notes (mahogany, black teakwood, dark oak, frosted lavender), not the proprietary formula.
Makes one 240 ml jar. Weigh 200 g soy wax, 16 g fragrance (8% load: 6 g mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender) and a CD-10 cotton wick (about 2 g).
1) Fix the wick centred in the jar. Melt wax to 75°C in a double boiler.
2) Cool to 60°C, add fragrance, stir slowly 2 minutes so it binds.
3) Pour at 55°C, tap out bubbles, keep the wick straight while it sets.
4) Cure 7 days before first burn for a fuller throw.
Light it after a fridge clean-out or emptying the kitchen bin, window cracked 10 minutes: the woods swallow stale-food and damp smells. Skip it while cooking, so burnt smells still warn you. Safety: trim wick to 5 mm, burn max 4 hours, never leave unattended, stop at 1 cm of wax."""


def main():
    output_dir = "/output" if os.path.isdir("/output") else "."
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    print(ENTRY_TEXT)
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
