#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — writes the one recipe line to out/entry.txt."""
import os
from pathlib import Path

LINE = ("Midnight Indomie fried noodles: crack the egg into the still-sizzling "
        "shallot oil and fold the noodles through exactly twice, so every "
        "strand wears the yolk like a blanket.")

def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/200 characters")

if __name__ == "__main__":
    main()
