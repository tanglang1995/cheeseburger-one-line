"""Write a one-line McDonald's-style cheeseburger recipe to entry.txt."""

import os
from pathlib import Path

RECIPE = (
    "Steam a soft bun; sear a thin salted beef patty, melt American cheese on "
    "it, add ketchup, mustard, diced onion and a pickle, wrap 30 seconds, eat."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
