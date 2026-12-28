#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one ultra-polite rule for the shared office microwave.

Stdlib only. Writes the chosen line to $MAKEFUN_OUTPUT_DIR/entry.txt when
that environment variable is set, otherwise to /output/entry.txt when that
directory exists, otherwise to ./entry.txt. The line is validated
(1-160 characters, single line, UTF-8) before writing and verified by
reading the file back afterwards.
"""

import os
import sys
from pathlib import Path

LINE = (
    "With deepest gratitude, please wipe your splatter "
    "— nobody ordered their lunch pre-seasoned with yours."
)


def validate(line: str) -> None:
    if not isinstance(line, str):
        raise TypeError("line must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line must not contain control characters")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    # Round-trip through UTF-8 so a non-encodable line fails before writing.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line must round-trip through UTF-8")


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path.cwd() / "entry.txt"


def main() -> int:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    # Write via a sibling temp file, then rename, so entry.txt is never
    # left half-written if the process is interrupted mid-write.
    tmp_path = path.with_name(path.name + ".tmp")
    tmp_path.write_bytes(payload)
    tmp_path.replace(path)
    # Read back as bytes: exact UTF-8 payload, exactly one line.
    written = path.read_bytes()
    if written != payload:
        raise RuntimeError(f"read-back verification failed for {path}")
    if written.decode("utf-8").splitlines() != [LINE]:
        raise RuntimeError(f"entry.txt must contain exactly one line: {path}")
    print(f"Wrote {len(LINE)}-character rule to {path}")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
