#!/usr/bin/env python3
"""One Word From Your Ex — write exactly one word to /output/entry.txt.

Draft 2: "project" — revision of draft 1 ("roommate"). Roommate is
the textbook dead-relationship word: likely duplicated across the
field (byte-identical entries share one rate) and it names the living
arrangement more than the person. "project" is sharper and more
personal: the fixer-upper boyfriend she had to raise, fix and finish
herself. Shorter too (7 bytes), which helps the size tie-break.
"""

from pathlib import Path

WORD = "project"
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
