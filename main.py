"""Grandma's Funniest One-Liner - a make.fun bounty entry.

Writes one short line, the funniest text a grandma would send,
to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

LINE = "I wrote my recipes down wrong on purpose, sweetie. Your aunt's casserole dies with me. -Grandma"


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
