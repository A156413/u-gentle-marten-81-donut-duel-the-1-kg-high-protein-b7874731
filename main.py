"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
Deterministic: no network, no randomness, no clock.
"""

import os

RECIPE = """1 KG HIGH-PROTEIN DONUTS — pillowy, crisp, never greasy.

DOUGH (~30): 1 kg high-protein flour, 12 g instant yeast, 100 g sugar, 18 g salt, 2 eggs (100 g), 550 ml warm milk (38°C), 80 g soft butter, 1 tsp vanilla.

1. MIX: whisk dry ingredients. Add eggs, vanilla, milk; stir to a dough. Rest 10 min.
2. KNEAD 10–12 min until smooth and elastic; work in butter, knead 5 min more until it stretches thin.
3. PROOF: cover, rise 60–75 min at 26°C until doubled.
4. SHAPE: roll 1.5 cm thick; cut 8 cm rings, 3 cm holes. Rest 30–40 min until puffy; a poke springs back.
5. FRY at 175°C, 60–90 s per side, until golden. Drain on a rack.

TOPPINGS: (1) Vanilla glaze — 200 g icing sugar, 4 tbsp milk, 1 tsp vanilla; dip warm donuts. (2) Cinnamon sugar — 150 g sugar + 2 tsp cinnamon; toss warm.

TIPS: (1) Hold oil at 175°C — cooler soaks grease, hotter browns raw middles. (2) Don't over-proof: collapsed rings fry flat. (3) Fry small batches so oil stays at 175°C; keep donuts sealed to stay soft."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)


if __name__ == "__main__":
    main()
