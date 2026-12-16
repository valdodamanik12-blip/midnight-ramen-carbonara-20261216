"""Write the 2 AM three-ingredient snack recipe entry."""

import os
from pathlib import Path

ENTRY = """Midnight Ramen Carbonara

Ingredients (exactly three):
1. 1 pack instant ramen noodles (seasoning included)
2. 1 egg
3. 1 slice cheese

Steps:
1. Cook the noodles 2 minutes, then drain off almost all the water, leaving just a splash. Stir in the seasoning.
2. Off the heat, crack in the egg and stir fast for 30 seconds until it turns glossy and coats every strand.
3. Lay the cheese on top, lid on for 30 seconds to melt, then stir once and eat straight from the pot.

Creamy, salty, slurpy — tastes like carbonara, costs one pot and five sleepy minutes.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
