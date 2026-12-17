"""One-line prediction for ordinary life in 2030."""

import os
from pathlib import Path


# The joke lives in the contrast: checkout gets faster,
# but grandma's soup-based loyalty program still wins.
PREDICTION = (
    "In 2030, my grandma will still outrun self-checkout "
    "by knowing every cashier's birthday and arriving with emergency soup."
)


def render() -> str:
    """Return the prediction as a single tidy line."""
    return " ".join(PREDICTION.split())


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
