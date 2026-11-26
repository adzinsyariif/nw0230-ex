#!/usr/bin/env python3
"""One Word From Your Ex — write exactly one word to /output/entry.txt.

Draft 1: "roommate" — the classic dead-relationship word. An ex who
stopped being a partner and became someone you split rent with.
"""

from pathlib import Path

WORD = "roommate"
OUT = Path("/output/entry.txt")


def main() -> None:
    word = WORD
    # Gate: UTF-8 text of 1 to 24 characters, not only white space,
    # and the task asks for exactly one word.
    assert 1 <= len(word) <= 24, "word must be 1-24 characters"
    assert word.strip() == word and word, "word must not be blank"
    assert len(word.split()) == 1, "entry must be exactly one word"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(word, encoding="utf-8")
    written = OUT.read_text(encoding="utf-8")
    assert written == word, "read-back mismatch"
    print(f"wrote {len(written)} chars to {OUT}: {written!r}")


if __name__ == "__main__":
    main()
