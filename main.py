"""One instant noodle pack, one genius upgrade, one sentence.

The whole trick is timing plus emulsion: undercook, then finish in
the pan so butter, chili crisp, and peanut butter coat every strand.
Writes the entry to entry.txt in the make.fun output directory.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Drain noodles 90s early; toss in the hot pan with 1 tbsp butter, "
    "2 tsp chili crisp, 1 tbsp peanut butter, half the packet, a "
    "splash of noodle water, and a jammy 6-minute egg."
)
MAX_CHARS = 180


def main() -> int:
    if len(ENTRY) > MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}", file=sys.stderr)
        return 1
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    if "chili crisp" not in ENTRY or "90s" not in ENTRY:
        print("entry must keep its technique and timing", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        out_file.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {out_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
