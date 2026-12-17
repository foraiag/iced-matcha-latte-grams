#!/usr/bin/env python3
"""Emit the iced matcha latte recipe for the make.fun harness.

Ratios for one balanced glass: 4g ceremonial matcha whisked in 60g
water (1:15), layered over 180g milk sweetened with 10g syrup or
honey. Checked against the 500-character gate before writing.
"""

import os
import sys

TEXT = """4g ceremonial matcha, 60g water at 75°C, 180g cold milk, 10g honey or simple syrup, 120g ice.
Sift matcha into a bowl, add water, and whisk in fast W/M strokes for 20–30 seconds until glossy, foamy, and clump-free. Stir sweetener into milk, pour milk over ice, then slowly pour matcha over a spoon's back so it layers. Stir before drinking.
Tip: keep water at 70–80°C—hotter turns ceremonial matcha bitter; 1:15 matcha-to-water keeps it vivid under milk."""
LIMIT = 500
REQUIRED = ("4g ceremonial matcha", "60g water", "180g cold milk", "10g")


def validate(text):
    """Return every way the recipe could fail the gate or the brief."""
    problems = []
    if not text.strip():
        problems.append("blank entry")
    if len(text) > LIMIT:
        problems.append(f"{len(text)} characters exceeds {LIMIT}")
    if text.strip() != text:
        problems.append("leading or trailing whitespace")
    for marker in REQUIRED:
        if marker not in text:
            problems.append(f"missing gram quantity: {marker}")
    for step in ("whisk", "layer"):
        if step not in text.lower():
            problems.append(f"missing step: {step}")
    return problems


def destination():
    """Harness output when mounted, otherwise a folder beside the script."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main():
    issues = validate(TEXT)
    if issues:
        for issue in issues:
            print(f"invalid entry: {issue}", file=sys.stderr)
        return 1
    path = destination()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(f"wrote {len(TEXT)} characters to {path}")
    print(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
