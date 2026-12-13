#!/usr/bin/env python3
"""Coco Mademoiselle at Home: one short, simple DIY recipe.

An original inspired-by blend (not Chanel's formula) that rebuilds the
Coco Mademoiselle scent at home from its public notes: Sicilian orange
and bergamot on top; May rose, jasmine and lychee in the heart; patchouli,
vetiver, vanilla and white musk at the base. Simple enough for a beginner
with ordinary ingredients and household equipment.

program/v1: the grader reads /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Gate: UTF-8 text of 1 to 800 characters, not only whitespace.
Deterministic, stdlib only, no network, no randomness.
"""

import os

TITLE = "COCO MADEMOISELLE AT HOME \u2014 an original inspired-by blend. Makes 10 mL EdP."
CONCENTRATE = (
    "Concentrate (2 mL, ~40 drops): Sicilian orange 6, bergamot 5, "
    "May rose 6, jasmine 5, lychee 3, patchouli 4, vetiver 3, "
    "vanilla 3, white musk 3."
)
MIX = (
    "Mix in a small amber bottle: citrus first, then May rose, jasmine "
    "and lychee; finish with patchouli, vetiver, vanilla and white musk. "
    "Swirl gently, never shake."
)
MACERATE = (
    "Macerate 2 weeks cool and dark, swirling daily; then add 8 mL "
    "perfumer's alcohol (95%) for a 20% EdP. Rest 48 hours, chill "
    "overnight, filter."
)
RESULT = (
    "Result: bright citrus opening, soft rose-jasmine heart with lychee, "
    "warm patchouli-vanilla-musk dry-down \u2014 Coco Mademoiselle's "
    "sparkling floral-oriental character."
)
WEAR = (
    "Wear: 1-2 sprays on pulse points. Store cool and dark. "
    "Patch-test first; alcohol is flammable."
)

RECIPE = "\n".join([TITLE, CONCENTRATE, MIX, MACERATE, RESULT, WEAR])

assert 1 <= len(RECIPE) <= 800, f"recipe is {len(RECIPE)} chars"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
