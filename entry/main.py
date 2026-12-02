# banana-cake-01 entry (Python 3.13, standard library only).
# Writes one classic one-pound banana cake recipe to /output/entry.txt.
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

RECIPE = """ONE POUND BANANA CAKE
Oven to 175°C (350°F); grease a 23x13 cm loaf pan.
Cream 1 lb (454 g) soft butter with 1 lb (454 g) sugar 3 min to pale. Beat in 1 lb (454 g) eggs (8-9) one at a time, plus 2 tsp vanilla. Mash 1 lb (454 g) very ripe bananas (3-4) until smooth. Fold in 1 lb (454 g) flour, 2 tsp baking powder, 1 tsp soda, 1 tsp salt, alternating with banana, until just combined. Pour in.
Bake 60-70 min until deep golden, springy, skewer clean, edges pulling away. Cool 15 min in pan, then on rack.
Tight, buttery, moist crumb; caramel crust; warm banana, brown-butter aroma; deep honeyed flavour.
Variations: add 100 g dark chocolate and a pinch of chilli for a spiced loaf; or brown sugar with sliced banana and Demerara on top for a sticky caramel crown.
Tips: black-speckled bananas, starch turned to sugar, so flavour comes through. Cream butter and sugar fully, trapped air lifts the cake evenly. Stop at the last streak of flour, overmixing builds gluten and dries the crumb."""


def main():
    out = Path(OUTPUT_DIR)
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE, encoding="utf-8")

if __name__ == "__main__":
    main()
