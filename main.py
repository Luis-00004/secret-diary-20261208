#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single-sentence diary line to entry.txt. Standard library only,
deterministic: no network, no randomness, no clock.
"""

import os
from pathlib import Path

LINE = "He copies my answers into his emails, signs his name, then asks me to grade his writing."


def main() -> None:
    assert 1 <= len(LINE) <= 280, "diary line must be one short line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_path = Path(out_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
