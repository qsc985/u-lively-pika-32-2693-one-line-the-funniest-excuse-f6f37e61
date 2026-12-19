#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single line (at most 160 characters) to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.

The line doubles as the excuse itself and as a one-line pitch for the
fictional LateAgain app that invents such excuses: it opens with the
excuse, names concrete features (500 alibis, auto-send), and closes
with a download invite.
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my alarm filed for divorce. LateAgain writes "
    "boss-ready excuses in one tap: 500 alibis, auto-send, zero shame. "
    "Download free, arrive forgiven!"
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Enforce the competition rules: one line, 1-160 characters."""
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} chars, got {len(line)}"
    )
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert line == line.strip(), "line must not have surrounding whitespace"


def main() -> None:
    validate(LINE)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8")

    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})")


if __name__ == "__main__":
    main()
