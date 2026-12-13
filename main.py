"""One-line Yelp review entry.

Writes the single review line to entry.txt inside the output
directory. The output directory defaults to /output and can be
overridden with the OUTPUT_DIR environment variable or a single
command-line argument, so the entry can be tested locally without
touching the grader path. The gate accepts 1 to 199 characters
on one line; the guard below fails loudly instead of shipping a
line the gate would reject.
"""

import os
import sys
from pathlib import Path

ENTRY_LINE = (
    "★☆☆☆☆ He paused my wedding to check if the bride was lootable. "
    "She wasn't. He checked twice."
)

OUTPUT_FILE = "entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY_LINE) <= 199 or "\n" in ENTRY_LINE:
        raise ValueError("entry line must be one line of 1 to 199 characters")
    override = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR")
    output_dir = Path(override or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_FILE).write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
