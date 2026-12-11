"""Write the hojicha and toasted sesame doughnut recipe to /output/entry.txt.

The entry text is kept verbatim in ENTRY below, ending with a single
trailing newline, and is written as UTF-8 so the degree signs and
en dashes in the temperatures and timings survive intact.
"""

import os

ENTRY = """Dough: 300g bread flour, 6g hojicha powder, 40g sugar, 5g instant yeast, 5g fine salt, 140ml milk at 35°C, 1 egg (50g), 40g soft unsalted butter.
Mix all but butter 4 min; add butter, knead 6–8 min until smooth, elastic and passing windowpane test (slightly tacky is fine). Cover, rise 60–75 min at 24–26°C until doubled.
Divide into 10×57g balls; rest 10 min covered. Flatten to 7cm discs, poke and stretch a 3cm hole in each. Proof on floured parchment 35–45 min until puffy; a fingertip dent springs back slowly, leaving a slight mark.
Heat 5cm neutral oil in a heavy pot to 175°C. Fry 3–4 at a time, 60–75 sec per side, until deep golden; let oil return to 175°C between batches. Drain on a rack 5 min.
Glaze: whisk 140g icing sugar, 4g hojicha, pinch of salt and 25–30ml milk to a thick ribbon that holds 3 sec. Dip warm tops, let excess drip, sprinkle 15g toasted sesame seeds at once. Rest 10 min. Best within 4 hours; store airtight at room temperature up to 1 day.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
