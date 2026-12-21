"""Write the make.fun Santa late delivery entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Ho ho ho. Sorry I am late. Your gift slipped behind the sleigh seat in "
    "2019. I just found it next to a candy cane. Merry Christmas."
)
LIMIT = 140


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} characters, limit is {LIMIT}"
    assert "\n" not in ENTRY, "entry must be one line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"Characters: {len(ENTRY)}/{LIMIT}")
    print(f"Wrote: {out_file}")


if __name__ == "__main__":
    main()
