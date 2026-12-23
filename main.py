"""Write the one-line elevator excuse to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I stopped between 2 and 3 so the inspector could sit with my "
    "inspection sticker: expired since March, signed by him, avoiding "
    "eye contact."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("ENTRY must be 1-160 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
