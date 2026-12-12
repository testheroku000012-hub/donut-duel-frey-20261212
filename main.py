#!/usr/bin/env python3
"""Write the Donut Duel entry recipe to /output/entry.txt."""
from pathlib import Path

ENTRY = """Potato Doughnuts, Brown-Butter Maple Glaze (makes 10)
Dough: 400g bread flour, 120g mashed potato, 50g sugar, 7g instant yeast, 8g salt, 120ml milk (40C), 1 egg (50g), 45g melted butter.
Glaze: 180g icing sugar, 45ml maple syrup, 30g brown butter, 15ml milk, 1g salt. Top: 40g chopped toasted pecans; flaky salt.
1. Boil 150g peeled potato till tender; mash smooth, weigh 120g, cool to warm.
2. Whisk flour, sugar, yeast, salt; add potato, milk, egg. Knead 3 min, add butter, knead 5-7 min till smooth, tacky not sticky, stretches thin without tearing.
3. Cover, proof 60-75 min till doubled. Divide 10x80g, ball, flatten 2cm thick, stretch centre holes to 3cm. Cover, rest 30-40 min till puffy.
4. Heat 5cm oil to 175C (thermometer). Fry 3 at once, 60-75 sec/side, till deep golden, 90C inside. Drain 2 min; reheat oil to 175C between batches.
5. Brown butter till nutty; whisk into icing sugar, maple, milk, salt. Dip warm doughnuts; add pecans + flaky salt. Set 10 min; eat today.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
