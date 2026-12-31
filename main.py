#!/usr/bin/env python3
"""Print the bus's one-sentence excuse and write it to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path


def load_line() -> str:
    # entry.txt must contain exactly this one line, byte-identical to line.txt stripped.
    here = Path(__file__).resolve().parent
    return (here / "line.txt").read_text(encoding="utf-8").strip()


def main() -> None:
    line = load_line()
    # Write entry.txt only when MAKEFUN_OUTPUT_DIR is set; always print the line.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
