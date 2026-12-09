#!/usr/bin/env python3
"""Write the competition entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads entry.txt next to this script, validates it (one line, 1-140
characters, not only whitespace, UTF-8), and copies it to the output
directory (default /output) with mode 0644. On invalid entry, exits 1
and writes no file.
"""

import os
import sys
from pathlib import Path

MIN_LEN = 1
MAX_LEN = 140


def main() -> int:
    here = Path(__file__).resolve().parent
    src = here / "entry.txt"
    try:
        text = src.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read entry.txt: {exc}", file=sys.stderr)
        return 1

    lines = text.splitlines()
    if len(lines) != 1:
        print(f"error: entry must be exactly one line, got {len(lines)}",
              file=sys.stderr)
        return 1
    line = lines[0]
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        print(f"error: entry must be 1-140 characters, got {len(line)}",
              file=sys.stderr)
        return 1
    if not line.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(line + "\n", encoding="utf-8")
        os.chmod(out_path, 0o644)
        # Verify what was written before reporting success.
        if out_path.read_bytes() != (line + "\n").encode("utf-8"):
            print("error: verification of written entry failed",
                  file=sys.stderr)
            return 1
    except OSError as exc:
        print(f"error: cannot write output: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {out_path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
