#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — one-line changelog entry.

Writes a single patch-note line for Planet Earth v2.0 to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: out/entry.txt next to this file).
Deterministic, stdlib only, no network.
"""

import os
from pathlib import Path

ENTRY = "Fixed a bug where traffic jams only spawned when you were already late."


def main() -> None:
    # Self-check: the entry must pass the 1-180 char, non-blank gate.
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 180:
        raise SystemExit(
            f"entry fails gate: {len(ENTRY)} chars: {ENTRY!r}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        target = Path(out_dir) / "entry.txt"
    else:
        target = Path(__file__).resolve().parent / "out" / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
