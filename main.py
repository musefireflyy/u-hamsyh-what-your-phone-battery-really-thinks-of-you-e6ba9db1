import os
from pathlib import Path

# The verdict is sharper when the charger was plugged in all along:
# the battery is dying, but the avoidance is clearly mutual.
LINE = (
    "I'm at 3% because you doomscrolled beside a plugged-in charger "
    "for six hours; honestly, we're both running on avoidance."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
