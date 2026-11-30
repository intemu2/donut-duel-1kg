"""Brioche-style 1-kg high-protein donut recipe, written out for grading."""

import os

ENTRY = "\n".join([
    "BRIOCHE-STYLE 1-KG PROTEIN DONUTS - RICH, PILLOWY, BAKERY-SOFT",
    "Dough: 1 kg high-protein flour, 11 g instant yeast, 120 g sugar, 4 eggs (200 g), 300 ml warm milk, 120 g soft butter, 10 g salt.",
    "1. Whisk flour, yeast, sugar and salt. Beat in eggs and warm milk; knead 10 min until smooth.",
    "2. Work in butter gradually; knead 5 min until silky and elastic.",
    "3. Cover; proof 75 min at 27C until doubled.",
    "4. Roll 2 cm thick, cut 8-cm rings, proof again 25 min.",
    "5. Fry at 175C, 2 min per side, until rich golden brown. Drain on a rack.",
    "Toppings: (1) Dark chocolate ganache: pour 150 g melted dark chocolate + 60 ml warm cream over each donut. (2) Honey-lemon glaze: 150 g icing sugar + 2 tbsp honey + 1 tbsp lemon juice; dip and set 10 min.",
    "Tips: fry at a steady 175C, too cool and donuts turn greasy, too hot and they stay raw inside; let the dough double fully, a rushed proof means flat donuts; butter-rich dough stays soft for days if cooled on a rack, never in a sealed bag while warm.",
])


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    raw = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    assert ENTRY.strip(), "entry must not be blank"
    assert not ENTRY.endswith("\n"), "no trailing newline"
    assert all(ord(c) < 128 for c in ENTRY), "entry must be pure ASCII"
    assert len(raw) == 981, "entry must be 981 bytes"
    with open(target, "wb") as f:
        f.write(raw)
    with open(target, "rb") as f:
        back = f.read()
    assert back == raw, "round-trip mismatch"
    print(f"wrote {len(ENTRY)} characters / {len(raw)} bytes to {target}")


if __name__ == "__main__":
    main()
