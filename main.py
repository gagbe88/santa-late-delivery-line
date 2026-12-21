"""Write the make.fun Santa late delivery entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Ho ho ho. Sorry I am late. Your gift slipped behind the sleigh seat in "
    "2019. Found it by a candy cane, still wrapped. Merry Christmas."
)
LIMIT = 140


def validate(entry: str) -> None:
    assert entry == entry.strip(), "entry must not have leading or trailing whitespace"
    assert "\n" not in entry, "entry must be one line"
    assert len(entry) <= LIMIT, f"entry is {len(entry)} characters, limit is {LIMIT}"
    assert entry.isascii(), "entry must be plain ASCII text"
    assert not any(token in entry.lower() for token in ("http://", "https://", "www.")), (
        "entry must not contain links"
    )


def main() -> None:
    validate(ENTRY)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"Characters: {len(ENTRY)}/{LIMIT}")
    print(f"Wrote: {out_file}")


if __name__ == "__main__":
    main()
