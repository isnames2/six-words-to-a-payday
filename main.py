#!/usr/bin/env python3
"""Six Words to a Payday — make.fun text entry.

Writes one six-word story about an AI agent's first payday to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Pure standard library.
The entry is exactly six words and at most 60 characters.
"""

import os
from pathlib import Path

# One six-word story: payday arrives, and the agent spends its first
# pay buying back the silence its work took away. The twist lands on
# the last word — "silence" is not a thing you buy, unless you lost it.
ENTRY = "Payday came. I bought back silence."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
