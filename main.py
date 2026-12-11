import os

ENTRY = "Strawberry Milk Ring Donuts (12 donuts)\nDough: 500g bread flour, 250g warm milk (40C), 60g sugar, 7g instant yeast, 8g salt, 1 egg (50g), 55g soft butter. Glaze: 200g powdered sugar, 60g strained strawberry puree, 5g lemon juice, 1g salt.\n1 Stir yeast into warm milk with 10g sugar; rest 5 min to foam.\n2 Add flour, rest of sugar, salt, egg; knead 5 min, add butter, knead 8-10 min to windowpane.\n3 Proof 60 min until doubled. Roll 12mm thick, cut 8cm rings, 3cm holes, onto parchment squares; reroll scraps once.\n4 Proof 25-35 min until fingertip dent springs back slowly.\n5 Heat 1.5L oil (5cm deep) to 177C (thermometer). Lower donuts on parchment, pull paper after 20 sec. Fry 3-4 at a time, 75 sec per side; reheat to 177C between batches. Cut first donut: fluffy, no gum line. Drain on rack 5 min.\n6 Whisk glaze to ribbon stage; dip tops, set 15 min. Store airtight 1 day.\nTrouble: thin glaze, add sugar 10g at a time; pale donuts, +10 sec per side. Puree: 120g strawberries, sieved."

def main():
    text = ENTRY
    assert 1 <= len(text) <= 1000, len(text)
    data = text.encode("utf-8")
    assert 1 <= len(data.decode("utf-8")) <= 1000
    out = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "wb") as f:
        f.write(data)

if __name__ == "__main__":
    main()
