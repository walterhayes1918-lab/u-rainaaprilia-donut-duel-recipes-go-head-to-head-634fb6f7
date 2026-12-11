#!/usr/bin/env python3
"""Entry for make.fun bounty: Donut Duel: Recipes Go Head to Head.

Writes the winning recipe to entry.txt inside MAKEFUN_OUTPUT_DIR
(or the current directory when the variable is unset) and prints it.
"""

import os

RECIPE = """Brown-Butter Yeasted Ring Donuts with Maple Glaze
================================================

Yield: 12 rings + 12 holes. Total time: about 2 hours 45 minutes
(including 2 rises). Fry oil: 175-180 C (350-360 F).

Why this recipe: a yeasted ring with real chew, a brown-butter and
maple glaze, and toasted pecans. Two beginner-proof checks tell you
exactly when the dough is ready -- the windowpane test after kneading
and the slow spring-back test before frying -- and a thermometer keeps
the oil steady so the centres cook through without turning greasy.

INGREDIENTS
-----------

Dough:
- 500 g (4 cups) bread flour
- 60 g (1/4 cup + 1 tbsp) granulated sugar
- 7 g (2 1/4 tsp) instant yeast
- 10 g (1 1/2 tsp) fine salt
- 240 ml (1 cup) whole milk, lukewarm (38 C / 100 F)
- 2 large eggs (about 100 g), room temperature
- 60 g (4 tbsp) unsalted butter, softened
- 1 tsp vanilla extract

Frying:
- 1.5 L (6 cups) neutral oil (canola or vegetable)

Maple-brown butter glaze:
- 60 g (4 tbsp) unsalted butter
- 120 g (1 cup) powdered sugar
- 60 ml (1/4 cup) pure maple syrup
- 1 tbsp whole milk
- Pinch of flaky salt
- 40 g (1/3 cup) toasted pecans, chopped, to finish

METHOD
------

1. Brown the butter for the glaze first: melt 60 g butter in a light
   pan over medium heat, 3-4 minutes, swirling until it smells nutty
   and the milk solids turn amber. Pour into a bowl and set aside.

2. Mix the dough: whisk the flour, sugar, yeast and salt in a large
   bowl. Add the lukewarm milk, eggs and vanilla. Mix until a shaggy
   dough forms, then knead 8-10 minutes (stand mixer, dough hook,
   medium speed) until smooth and elastic. Add the softened butter a
   tablespoon at a time, kneading 2-3 minutes more until fully
   absorbed and the dough passes the windowpane test -- a small piece
   stretches thin without tearing.

3. First rise: shape into a ball, place in a lightly oiled bowl and
   cover. Rise 60-75 minutes at 24-27 C (75-80 F) until doubled.

4. Shape: punch down gently and roll to 1.2 cm (1/2 inch) thick on a
   floured surface. Cut 12 rings with a 9 cm (3 1/2 in) cutter and a
   3 cm (1 1/4 in) hole cutter. Re-roll the scraps once for the
   holes. Place on parchment squares and cover loosely.

5. Second rise: 30-40 minutes until puffy -- a fingertip pressed in
   springs back slowly. Do not over-proof; over-proofed rings
   collapse in the oil.

6. Fry: heat the oil to 175 C (350 F) in a heavy pot, keeping a
   thermometer clipped on. Fry 3-4 rings at a time, 60-75 seconds
   per side, until deep golden. The holes take 45 seconds per side.
   Drain on a wire rack over paper towels for 5 minutes.

7. Glaze: whisk the brown butter, powdered sugar, maple syrup, milk
   and salt until smooth and pourable. Dip each warm (not hot) donut
   top-side down, twist, lift, and let the excess drip for 10
   seconds. Sprinkle pecans while the glaze is wet. Set 15 minutes
   before eating.

GLAZE
-----

The glaze is the brown-butter and maple mixture in step 7: browned
butter whisked with powdered sugar, maple syrup, milk and a pinch of
flaky salt, finished with toasted pecans. Dip while the donuts are
warm so the glaze clings and sets glossy, not while they are hot --
hot donuts melt it straight off.

TIPS
----

- Keep the oil between 175 and 180 C the whole time. Below that the
  donuts drink oil; above it they brown before the centres cook.
- Fry in small batches. Crowding the pot drops the oil temperature.
- Eat the same day. Leftovers keep overnight in an airtight box and
  are best warmed 10 seconds in the microwave.
- Serve with hot black coffee or cold milk. The maple glaze is sweet,
  so a bitter drink balances the plate.

WHEN TO MAKE IT
---------------

Tonight. The dough needs under three hours from bowl to plate, most
of it hands-off rising, and the glaze comes together in five minutes
while the donuts cool.
"""

assert RECIPE.strip(), "Recipe must not be empty"
assert "GLAZE" in RECIPE, "Recipe must contain the glaze section"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
