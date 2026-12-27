#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Emit one line: a complete pancake recipe in a single sentence.

Ratio first (1 cup flour to ¾ cup buttermilk), then egg, sugar,
baking powder and salt, a 10-minute rest, and only then the soda
with its lemon acid -- added last so the fizz lifts the stack in
the pan instead of dying in the bowl during the rest. Butter in
the pan at 375°F, and the flip cue is bubbles that stay open.

The line won a 12-variant blind tournament (see TOURNAMENT.md) over
whipped-white, caramel-flip, cornmeal, ricotta, seltzer, brown
butter and five other angles, then was revised once: "then stir in
... with lemon juice" became "add ... + lemon last for fresh lift"
and the pan gained its butter, landing at 199 of 200 characters.

Output goes to entry.txt inside $MAKEFUN_OUTPUT_DIR, falling back to
$OUTPUT_DIR, then /output. The line is also printed to stdout.
Standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Rest 1 cup flour, ¾ cup buttermilk, 1 egg, 2 Tbsp sugar, "
    "1 tsp baking powder, ½ tsp salt 10 min, add ½ tsp soda + "
    "1 tsp lemon last for fresh lift, fry in butter at 375°F, "
    "flip when bubbles stay open."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Raise ValueError unless line is a legal one-line entry."""
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be a single sentence")


def resolve_output_dir(env: dict) -> Path:
    """MAKEFUN_OUTPUT_DIR wins, then OUTPUT_DIR, then /output."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = env.get(key, "").strip()
        if chosen:
            return Path(chosen).expanduser()
    return Path("/output")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    destination = resolve_output_dir(os.environ)
    destination.mkdir(parents=True, exist_ok=True)
    output = destination / "entry.txt"
    output.write_text(ENTRY + "\n", encoding="utf-8")
    output.chmod(0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
