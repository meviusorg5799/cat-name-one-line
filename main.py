#!/usr/bin/env python3
"""Write the cat-name entry to /output/entry.txt.

Reads entry.txt beside this script, validates the gate limits
(1-280 characters, not only whitespace), and writes it plus a
trailing newline to the output directory.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).parent
    src = here / "entry.txt"
    if not src.is_file():
        print(f"error: {src} not found", file=sys.stderr)
        return 1
    text = src.read_text(encoding="utf-8").strip()
    if not text:
        print("error: entry is empty or only whitespace", file=sys.stderr)
        return 1
    if len(text) > 280:
        print(
            f"error: entry is {len(text)} characters, over the 280 limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    print(f"wrote entry ({len(text)} chars) to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
