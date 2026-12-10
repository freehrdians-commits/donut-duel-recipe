#!/usr/bin/env python3
"""Pandan-Coconut Donuts — entry for the Donut Duel bounty.

Writes the recipe to entry.txt inside the output directory named by
MAKEFUN_OUTPUT_DIR (falling back to /output). Standard library only.
"""

import os
from pathlib import Path

RECIPE = (
    "Pandan-Coconut Donuts \u2014 Makes 12. "
    "Dough: 320g bread flour, 7g instant yeast, 50g sugar, 4g fine salt, "
    "120ml warm coconut milk (40\u00b0C), 1 tsp pandan extract, 1 egg, "
    "40g butter, melted and cooled. "
    "Frying: 1L neutral oil. "
    "Glaze: 120g icing sugar, 30ml coconut milk, 1 tsp pandan extract, "
    "20g toasted coconut flakes. "
    "1. Whisk flour, yeast, sugar, salt. Add coconut milk, pandan and egg; "
    "knead 8 min until smooth and elastic. "
    "2. Knead in butter, 2 min. Cover; rise 60\u201375 min until doubled. "
    "3. Roll 1.5cm thick; cut 8cm rings with 3cm holes. Rest 30 min until puffy. "
    "4. Fry in oil at 175\u00b0C (350\u00b0F), 60\u201375 sec per side, until deep golden. "
    "Drain on a rack 2 min. "
    "5. Whisk glaze until smooth and pale green; dip tops of warm donuts, "
    "sprinkle with coconut. Eat within 4 hours."
)


def main() -> None:
    # The sealed scorer only accepts UTF-8 text of 1 to 1000 characters.
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(f"recipe is {len(RECIPE)} characters; gate is 1-1000")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(RECIPE, encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
