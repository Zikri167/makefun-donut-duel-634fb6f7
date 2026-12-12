import os

ENTRY = """Lemon-Poppy Rings (12)
bread flour 500g, milk 250g, 40C, sugar 60g, instant yeast 7g, salt 8g, egg 50g, butter 50g, zest 6g.
Glaze: icing sugar 180g, lemon juice 35g, salt 1g; poppyseed 8g.
1 Stir yeast, 10g sugar, into milk; rest 5min till foamy.
2 Add flour, 50g sugar, salt, egg, zest; mix shaggy, rest 15min.
3 Knead 4min, add butter, knead 8min to tacky windowpane (sticky: +5g flour).
4 Cover; proof 65min, 25C, until doubled.
5 Roll 12mm; cut 8cm rings/3cm holes on parchment; rest scraps 10min, reroll once.
6 Proof 30min until fingertip dent rebounds slowly.
7 Heat 1.5L neutral oil (5cm deep) to 177C; hold 175-178C on thermometer. Test hole 60sec: pale, wait; dark, lower heat.
8 Fry 3/batch (paper off at 20sec) 75sec/side; holes alone 55sec; reheat oil. Split first ring: set centre, no gum (gummy +10sec/side; dark oil -3C).
9 Drain on rack 5min. Whisk glaze to thick ribbon (+10g sugar if thin, +2g juice if thick). Dip warm tops, scatter seeds now, set 15min; eat in 6h, seal 1 day."""


def main():
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-1000")
    out = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
