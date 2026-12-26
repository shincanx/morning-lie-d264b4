"""A dawn dream evaporating between the pillow and the kettle.

The lie here is not ambition or exercise; it is the sleepy confidence at
6:52 that a whole dream will stay filed in memory without a note. By the
time the kettle boils, the plot has thinned to a landlord, a staircase,
and the odd certainty of owing someone money. That shrinking cast is the
specific, recognisable part: every morning the dream feels unforgettable,
and every morning only its strangest furniture survives breakfast.
"""

import os
from pathlib import Path


ENTRY = (
    '"I\'ll remember this dream without writing it down," I decide at 6:52, '
    "and by the time the kettle boils it's just a landlord, a staircase, "
    "and the certainty I owe someone money."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
