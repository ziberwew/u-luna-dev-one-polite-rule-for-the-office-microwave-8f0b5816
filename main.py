#!/usr/bin/env python3
"""Write the selected polite microwave rule (103/160 chars) to entry.txt."""
import os
from pathlib import Path

LINE = "With deepest gratitude, please wipe your splatter — nobody ordered their lunch pre-seasoned with yours."


def output_path() -> Path:
    # Priority: $MAKEFUN_OUTPUT_DIR, then /output, then current directory.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 160, "line length must be 1-160 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    encoded = LINE.encode("utf-8")
    assert encoded.decode("utf-8") == LINE
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    read_back = path.read_text(encoding="utf-8")
    assert read_back == LINE + "\n", "read-back mismatch"
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
