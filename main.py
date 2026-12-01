#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (1-600 chars) to /output/entry.txt.
Deterministic, stdlib only, no network, no process.cwd().
"""

import os
from pathlib import Path

ENTRY = (
    "One kilo of pizza, 130 g of protein \u2014 and it still tastes like pizza night. "
    "Start with a 300 g strong-flour dough folded with 200 g Greek yoghurt and one egg, "
    "so the base carries protein, not empty carbs. "
    "Stretch it thin, spread 120 g of rich tomato sauce, then load 150 g of low-fat "
    "mozzarella and 120 g of seasoned chicken breast, torn over the top. "
    "Bake 12 minutes at 240 \u00b0C in your home oven until the crust blisters and the cheese bubbles golden. "
    "No protein powder, no weird swaps \u2014 just a whole kilo of real pizza, crispy-edged and cheesy, "
    "that packs a bodybuilder\u2019s dinner into one tray."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip()
    if not 1 <= len(text) <= 600:
        raise SystemExit(f"entry length {len(text)} outside 1-600 chars")
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
