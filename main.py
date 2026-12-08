#!/usr/bin/env python3
"""Entry for make.fun: One sentence that makes a stranger smile.

Writes the single sentence to /output/entry.txt.
"""
import os

ENTRY = "Somewhere, a stranger is having a slightly better day just because you held a door, smiled back, or existed loudly in a quiet room — today, that stranger is me."


def main():
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip(), "entry must not be whitespace only"
    assert ENTRY.count("\n") == 0, "entry must be a single sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
