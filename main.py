"""Write the one-line laugh-off entry to the output directory.

Reads the shipped entry.txt next to this file and copies it verbatim to
<output>/entry.txt, where <output> is $MAKEFUN_OUTPUT_DIR or /output.
Python 3.13 standard library only. Deterministic: no network, no
randomness, no timestamps.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    if not source.is_file():
        print("entry.txt missing next to main.py", file=sys.stderr)
        return 1
    text = source.read_text(encoding="utf-8")

    if not 1 <= len(text) <= 200:
        print(f"entry.txt is {len(text)} characters; gate needs 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt is whitespace only", file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    # Fail fast if the copy did not land byte-identical.
    if target.read_bytes() != source.read_bytes():
        print("output entry.txt does not match entry.txt", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
