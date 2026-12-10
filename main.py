#!/usr/bin/env python3
"""Write the Donut Duel entry recipe to /output/entry.txt (deterministic)."""
import os
import sys

ENTRY = """Brown Butter Brioche Donuts with Maple Glaze (makes 10 rings)
Dough: 450g bread flour (3 1/2 cups), 50g sugar (1/4 cup), 6g instant yeast (2 tsp), 7g fine salt (1 1/4 tsp), 180g warm milk at 38C (3/4 cup), 3 large eggs (150g), 100g browned butter, cooled (7 tbsp), oil for frying.
1. Brown butter 4 minutes until nutty; cool 10 minutes. Mix flour, sugar, yeast and salt with milk and eggs 3 minutes. Knead in butter gradually, then knead 10 minutes until glossy.
2. Proof covered 60 minutes at 24-26C until doubled. Chill 20 minutes for easy rolling. Roll 12mm thick, cut 85mm rings with 30mm holes; proof 25 minutes until puffy.
3. Fry in oil at 176C for 80 seconds per side until mahogany-gold; drain 2 minutes.
Glaze: whisk 220g icing sugar (1 3/4 cups), 60ml maple syrup (1/4 cup), 15ml milk (1 tbsp) and 1g salt. Dip warm donuts; set 10 minutes.
Serve warm; centres should feel light and springy. Keep airtight up to 1 day, refresh 5 minutes at 160C."""


def validate(text):
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    path = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        written = f.write(ENTRY)
    if written != len(ENTRY):
        raise OSError("short write while saving the entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
