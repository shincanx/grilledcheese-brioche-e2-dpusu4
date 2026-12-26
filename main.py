"""Brioche, Fontina, Apple Butter — one line, cooked exactly as written.

Why this combination holds together:

- Brioche brings a sweet, buttery, egg-enriched crumb. That sweetness is
  deliberate: it browns into a deep golden crust and gives the salty
  cheese something to contrast with, bite after bite.
- Salted butter belongs on the outside faces. There it fries the crumb
  crisp and lacy, seasons the crust, and keeps the interior soft.
- Fontina is chosen for the melt — supple, nutty, eager to flow at low
  heat — while aged cheddar supplies the sharp, savoury backbone that a
  purely mild cheese would leave missing.
- Apple butter goes on as a thin smear, never a thick layer. Its
  concentrated apple sweetness and soft acidity cut the richness of two
  cheeses and butter without sogging the bread or tipping into dessert.
- Low and slow, three minutes a side, respects the brioche: its sugars
  scorch over high heat long before the centre warms through.
- The lid for the final minute traps steam in the pan. That gentle
  steam finishes melting the middle, relaxes the crumb, and sets up a
  long, clean cheese pull instead of a torn, half-melted centre.
- Restraint is the point: no herbs, no sauce, no extras — sweet bread,
  flowing fontina, sharp cheddar, fruit against fat, and patience.
"""

import os
from pathlib import Path

ENTRY = (
    "Brioche, salted butter outside, fontina and aged cheddar, "
    "a thin smear of apple butter, low and slow 3 minutes a side, "
    "lid on for the last minute to melt the middle."
)


def main() -> None:
    # Gate: one line, at most 200 characters, cookable exactly as written.
    # If the line ever grows past the cap, fail loudly here rather than
    # quietly serving a recipe the bounty would refuse to taste.
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
