import os
from pathlib import Path

ENTRY = """Strawberry Milk Ring Donuts (12)
Dough: bread flour 500g, milk 250g at 40C, sugar 60g, instant yeast 7g, salt 8g, egg 50g, soft butter 55g.
Glaze: powdered sugar 200g, strawberry puree 60g, lemon juice 5g, salt 1g. Puree: blend 120g strawberries, strain.
1 Stir yeast + 10g sugar into warm milk; rest 5 min till foamy.
2 Add flour, rest of sugar, salt, egg; knead 5 min. Add butter; knead 8-10 min to windowpane.
3 Proof covered at 24-26C for 60 min till doubled.
4 Roll 12mm thick; cut 8cm rings, 3cm holes, onto parchment; reroll scraps once.
5 Proof 25-35 min till a fingertip dent springs back slowly.
6 Heat 1.5L oil (5cm deep) to 177C by thermometer. Lower donuts on parchment; pull paper off after 20 sec.
7 Fry 3-4 at a time, 75 sec per side. Reheat oil to 177C between batches.
8 Split first donut: set centre, no gummy line. Drain on rack 5 min.
9 Stir glaze till it ribbons; dip tops, drip, set 15 min.
Keep airtight 1 day. Runny glaze: add sugar 10g at a time. Pale: +10 sec per side."""


def main():
    text = ENTRY
    count = len(text)
    if count < 1 or count > 1000:
        raise SystemExit(f"entry length {count} outside 1-1000")
    text.encode("utf-8")
    target = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"wrote {count} chars to {target}")


if __name__ == "__main__":
    main()
