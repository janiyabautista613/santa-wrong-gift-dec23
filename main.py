# SPDX-License-Identifier: MIT
"""Santa's funniest excuse for the wrong gift.

Writes one funny line in English to /output/entry.txt, per the make.fun
bounty u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec.
The gate: UTF-8 text of 1 to 200 characters, not only white space.
"""

from pathlib import Path

ENTRY = (
    "Ho ho ho — sorry, kiddo, I tested your drone, fell in love over the "
    "rooftops, panicked, and left you my emergency socks instead; they're "
    "still warm."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Write the entry line to *path*, creating parent directories."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
