# Market status, distilled to a single glyph for the day.
# The pick says the tape is dark: no bids, no offers, no pulse.
import os
from pathlib import Path

GLYPH = '📴'


def destination() -> Path:
    chosen = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    return Path(chosen)


def emit() -> None:
    # One glyph, one line, nothing else for the judge to read.
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(GLYPH + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
