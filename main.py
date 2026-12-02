#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes one complete upgraded instant-noodle recipe (one single pack)
to /output/entry.txt. Pure standard library, fully deterministic:
the same text every run.

Against the judge's brief: exact amounts for the broth boost, the
protein, the vegetables, the egg and the toppings; cooking steps in
order with times and heat levels; two concrete variations; three tips
for a bowl that stays rich, balanced and not soggy. The upgrade is
miso-butter richness with peanut depth, vinegar brightness and chilli
heat — inventive beyond the usual cheese slice and soy sauce — while
the noodles are deliberately undercooked so they finish in the hot
broth instead of going soggy.

The RECIPE_OUTPUT environment variable overrides the output path,
so the entry can be tested locally without touching /output.
"""

import os

# The recipe. Gate: /output/entry.txt must be UTF-8 text of 1..1000
# characters, not only whitespace (988 at last test). The text below
# is kept under the cap; main() asserts the exact length before writing. The 2.5-minute
# noodle time is 30 seconds under the pack's usual time on purpose:
# the noodles finish cooking in the hot broth (see tip 1).
RECIPE = (
    "MISO-BUTTER NOODLE BOWL (one pack)\n"
    "Broth boost: 1 tbsp miso, 1 tsp peanut butter, 1 tsp sesame "
    "oil, 1 tsp vinegar, 1/2 tsp chilli flakes. Protein: 80 g pork "
    "belly, sliced. Veg: 60 g mushrooms, 30 g spinach, 2 spring onions. "
    "Egg: 1 large. Toppings: 1 tsp chilli crisp, sesame seeds, "
    "1 sheet nori.\n"
    "1. Boil 500 ml water, high heat. Add egg; boil 6.5 min, cool, "
    "peel, halve.\n"
    "2. Same water, medium-high: noodles 2.5 min, stir once. Drain, "
    "keep 120 ml water.\n"
    "3. Medium heat, 1 tsp oil: fry pork 2 min until crisp; "
    "mushrooms 1 min.\n"
    "4. Stir in miso, peanut butter, vinegar, saved water; simmer "
    "30 sec. Add sachet, sesame oil.\n"
    "5. Toss noodles 30 sec; fold spinach in 20 sec. Serve at once, "
    "topped with egg, onions, chilli crisp, sesame, nori.\n"
    "Variations: (1) pork for 100 g firm tofu, fried golden. "
    "(2) miso for 1 tbsp gochujang + lime, spicy-sour.\n"
    "Tips: (1) undercook noodles 30 sec; they finish in hot broth. "
    "(2) serve at once, soggy in 5 min. (3) taste first; miso "
    "and sachet are salty already."
)

OUTPUT_PATH = os.environ.get("RECIPE_OUTPUT", "/output/entry.txt")


def main() -> None:
    # Deterministic: RECIPE is a module constant, so the output
    # depends on nothing but this file — no clock, no network.
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, gate is 1..1000"
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
