#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

The line is a paste-ready instruction that closes the broken verification
loop: an agent may not claim a fix is done until it has run the failing
test, watched it pass, and run the full suite for the files it touched.
"""

import os
import stat

ENTRY = (
    "Before you claim a fix is done, run the failing test, watch it pass, "
    "then run the full suite for the files you touched; report the exact "
    "commands and their results."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    text = ENTRY
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise IOError("written entry does not match the expected text")


if __name__ == "__main__":
    main()
