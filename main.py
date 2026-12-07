#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line (1-280 characters) promoting Indonesia to the world
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line puts the reader physically in three places — standing on
Mount Bromo's rim at sunrise, eating by hand in a Padang warung,
drifting over coral gardens in Raja Ampat — and ends on the booking
urge: the reader should wonder why they waited so long.
"""

import os
from pathlib import Path

# One line, at most 280 characters, promoting Indonesia through its
# mountains, food and beaches, written to make a first-time reader
# want to book a flight.
LINE = (
    "Stand on Bromo's rim at sunrise while the crater smokes below you, "
    "eat rendang with your hands in a Padang warung, then drift over "
    "coral gardens in Raja Ampat \u2014 and wonder why you waited this "
    "long to book the flight."
)


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
