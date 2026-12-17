"""One beginner perfume recipe inspired by Libre's public notes.

An original kitchen-table interpretation, not the proprietary
formula: lavender, mandarin, blackcurrant and petitgrain on top;
lavender, orange blossom and jasmine in the heart; musk, vanilla,
cedar and an ambergris accord in the base. Every ingredient is in
grams for one 30 g bottle, the amounts are checked to add up, and
the recipe must fit the 800-character gate before it is written
to entry.txt in the output directory.
"""
import os
from pathlib import Path

TOP = [("lavender oil", 1.2), ("mandarin oil", 0.8),
       ("blackcurrant bud absolute", 0.3), ("petitgrain oil", 0.5)]
HEART = [("lavender absolute", 0.6), ("orange blossom absolute", 0.5),
         ("jasmine absolute", 0.4)]
BASE = [("ambrette seed oil (musk)", 0.8), ("vanilla absolute", 0.6),
        ("cedarwood oil", 0.5), ("ambroxan (ambergris accord)", 0.2)]
ALCOHOL_G = 23.6
TOTAL_G = 30.0


def render_group(label, items):
    parts = [f"{name} {grams:g} g" for name, grams in items]
    return f"{label}: " + ", ".join(parts) + "."


def build_recipe():
    scent_g = sum(g for _, g in TOP + HEART + BASE)
    assert abs(scent_g + ALCOHOL_G - TOTAL_G) < 0.01, scent_g
    lines = [
        "Libre-inspired kitchen blend, one 30 g bottle (original "
        "interpretation, not the proprietary formula).",
        render_group("Top", TOP),
        render_group("Heart", HEART),
        render_group("Base", BASE),
        f"Add everything to a clean glass bottle with {ALCOHOL_G:g} g "
        "perfumer's alcohol. Cap and shake 30 seconds.",
        "Macerate 14 days in a dark cupboard, shaking daily, then "
        "chill overnight and coffee-filter into a spray bottle.",
        "Safety: patch-test one spray on your inner elbow and wait "
        "24 hours before wearing.",
    ]
    return " ".join(lines)


def main():
    recipe = build_recipe()
    assert 1 <= len(recipe) <= 800, f"recipe is {len(recipe)} chars, gate 800"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(recipe + "\n", encoding="utf-8")
    print(recipe)


if __name__ == "__main__":
    main()
