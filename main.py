"""Write the forgotten-password excuse to entry.txt.

The entry line is 134 characters, within the 140-character limit.
"""

import os
from pathlib import Path

ENTRY = (
    "I changed it at 2:47 a.m. after my cat Gerald walked across "
    "the keyboard, so now only Gerald knows it, and he's pretending "
    "he doesn't."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
