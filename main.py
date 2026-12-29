#!/usr/bin/env python3
"""Entry for "One-Line Recipe for the Perfect Pancakes" (make.fun).

One sentence, inside the 1-200 character gate, giving a complete recipe
a cook could follow tonight: 1 cup flour to 1 cup milk, 1 egg, 2 tsp
baking powder, a 10-minute rest, a medium-hot pan, and the bubble cue
for the flip. The memorable trick is frying in brown butter, which gives
the stack a nutty edge an ordinary recipe does not have.
"""

import os
import sys

PARTS = [
    "Whisk 1 cup flour, 1 cup milk, 1 egg and 2 tsp baking powder",
    "rest 10 minutes",
    "then fry in brown butter on medium heat",
    "and flip when the edges look dry",
]


def compose(parts):
    """Join the recipe steps into one fluent sentence."""
    return ", ".join(parts[:3]) + " " + parts[3] + "."


def check_gate(line):
    """Enforce the bounty gate: one line, 1-200 characters."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded")
    if len(line) < 1 or len(line) > 200:
        raise ValueError("entry must be 1-200 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    for required in ("1 cup flour", "baking powder", "rest", "medium heat", "flip"):
        if required not in line:
            raise ValueError("recipe is missing its %s" % required)
    return line


def main():
    line = check_gate(compose(PARTS))
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d chars" % len(line))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
