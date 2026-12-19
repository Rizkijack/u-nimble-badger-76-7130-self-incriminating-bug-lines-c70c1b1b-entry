"""Write the entry line for the make.fun "Self-Incriminating Bug Lines" comedy jam.

The program writes exactly one text to $MAKEFUN_OUTPUT_DIR/entry.txt (the
sandbox sets it to /output), keeping to the gate's 1..200 character cap.
"""
import os
from pathlib import Path

LINE = "I saved my grocery list over my thesis, now the grocery list has a bibliography"


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1..200 characters, got {len(text)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="")
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise SystemExit("entry.txt did not round-trip")
    print(f"wrote {len(written)} chars to {target}")


if __name__ == "__main__":
    main()
