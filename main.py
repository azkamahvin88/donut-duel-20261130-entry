"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe to /output/entry.txt.
Pure Python standard library only (os only) - no third-party packages,
no network, deterministic output.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS - pillowy, crisp, never greasy.

DOUGH (baker's % of flour): flour 1,000 g; warm milk 450 ml (45%); instant yeast 12 g (1.2%); sugar 120 g (12%); 2 eggs, 100 g (10%); butter 80 g (8%); salt 18 g (1.8%). Milk + eggs = 55% hydration. Makes 35.

1. Mix dry ingredients. Add milk and eggs; knead 8 min until smooth.
2. Rest 20 min - strong flour relaxes so gluten builds gently.
3. Knead in butter 5 min to windowpane: stretches thin, no tearing.
4. Proof 60-90 min at 28C until doubled. Roll 1.5 cm, cut 8 cm rings, rest 30 min until puffy.
5. Fry 170-175C, 60-90 sec a side, deep gold. Drain on a rack.

TOPPINGS: (a) Vanilla glaze: 150 g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm donuts. (b) Cinnamon sugar: 100 g sugar + 2 tsp cinnamon; toss hot donuts.

TIPS: 1) Oil 170-175C - cooler soaks grease, hotter browns raw centres. 2) Don't over-proof: puffy, not collapsed - over-proofed donuts drink oil. 3) Never skip the rest: strong flour turns tough without it.
"""

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
