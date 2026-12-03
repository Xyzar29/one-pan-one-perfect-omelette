"""One Pan, One Perfect Omelette -- make.fun entry.

Writes the recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when the harness sets it). The text is the whole entry: one complete
omelette recipe, 991 characters, inside the 1-1000 character gate.
"""

import os

RECIPE = """THE 90-SECOND BROWN-BUTTER OMELETTE
3 large eggs, 1 tbsp cold water, 1/8 tsp fine salt, 15 g unsalted butter, 30 g Gruyere (grated), 6 fresh sage leaves, pinch of black pepper.
1. Whisk eggs, water and salt for 20 seconds until uniform.
2. Melt butter in a 20 cm nonstick pan over medium heat, 60 seconds, until foaming and nutty. Fry sage 20 seconds until crisp; lift out.
3. Pour in eggs. Medium-low. Stir with a spatula 15 seconds, then let set 30 seconds, tilting so runny egg fills gaps.
4. Scatter Gruyere over one half; cook 30 seconds more so it melts. Fold at 75 seconds; slide onto a warm plate at 90 seconds. Top with sage and pepper.
VARIATIONS: (1) Smoky chorizo: swap Gruyere for 30 g manchego and 2 tbsp diced chorizo, fried first. (2) Garden: swap sage for chives and 3 tbsp sauteed mushrooms.
TIPS: (1) Cold water, not milk, steams the eggs fluffy. (2) Pull at 90 seconds; carryover heat finishes it. A dry pan means rubber. (3) Warm the plate: a cold plate steals the silk."""


def main():
    if not 1 <= len(RECIPE) <= 1000:
        raise ValueError(
            f"recipe must be 1-1000 characters, got {len(RECIPE)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write atomically: a crash mid-write must never leave a
    # partial entry.txt behind for the gate to read.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.replace(tmp_path, path)
    print(f"wrote {path} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
