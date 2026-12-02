"""One Pound, One Perfect Banana Cake.

Writes a single classic banana cake recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Standard library only,
no network, fully deterministic.
"""

import os

RECIPE = """ONE-POUND BANANA CAKE

Use 1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 8), very ripe bananas (about 4, skins black).

Heat oven to 180°C (350°F). Grease and line a 9-inch (23 cm) round cake tin.

Beat butter and sugar 4 minutes until pale and fluffy. Mash bananas until almost smooth. Beat in eggs one at a time, then stir in the bananas.

Fold in flour, 1 tsp baking powder and a pinch of salt, just until no dry streaks remain. Do not overmix.

Pour into the tin and bake 50-55 minutes, until golden and a skewer comes out clean. Cool in the tin 10 minutes, then turn out.

Soft, buttery, moist crumb, scented with warm caramelised banana.

VARIATIONS: 1) Stir in 100 g dark chocolate chips. 2) Add 1 tsp cinnamon and chopped walnuts.

TIPS: 1) Moist crumb: use black-skinned bananas; their sugars keep the cake tender. 2) Even rise: keep the oven door shut for the first 30 minutes. 3) Strong banana flavour: mash bananas very fine and add a splash of vanilla.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
