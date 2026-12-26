"""Write the one-line pancake recipe to the output directory."""
import os
from pathlib import Path

MAX_CHARS = 200
ENTRY = "Whisk 250g flour to 360ml buttermilk with 10g baking powder, 3g soda, 5g salt, 25g sugar, 2 eggs, 45g butter; barely mix, rest 10 min, fry med-low, flip as bubbles pop; trick: 30ml seltzer last."


def main() -> None:
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
