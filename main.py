"""Phone-battery verdict entry.

The joke lands hardest when the charger was plugged in the whole
time: the battery is dying, but the avoidance is clearly mutual.
"""

import os
from pathlib import Path

VERDICT = (
    "I'm at 3% because you doomscrolled beside a plugged-in charger "
    "for six hours; honestly, we're both running on avoidance."
)

# Nineteen words: comfortably inside the twenty-five-word gate.


def emit() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(VERDICT, encoding="utf-8")
    print(VERDICT)


if __name__ == "__main__":
    emit()
