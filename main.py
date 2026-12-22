"""Left-on-read excuse entry.

Writes the one-sentence entry to entry.txt under OUTPUT_DIR
(default /output), checking it against the 240-character gate.
"""

import os
import pathlib

LIMIT = 240

ENTRY = (
    "I read your text with my phone in my teeth and both hands holding "
    "my neighbor's ladder, and by the time he climbed down from the "
    "gutter three days later, replying felt like filing a late tax return."
)


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    out_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
