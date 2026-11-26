#!/usr/bin/env python3
"""One Word From Your Ex — write exactly one word to /output/entry.txt.

Final: "placeholder" — revision of draft 2 ("project"), itself a
revision of draft 1 ("roommate", the textbook dead-relationship word,
likely duplicated across the field). "project" still flatters: a
project is worth fixing, someone invested in him. "placeholder" is
darker and funnier: he was never the real choice, just kept the seat
warm until the real one arrived. It is dating vocabulary an ex
actually uses to her friends ("he was just a placeholder"), it lands
instantly, and no near synonym keeps its edge — "backup" and
"rebound" lose the seat-warmer sting. The entrant plainly knows it,
which is what makes it sting instead of merely insult.
"""

from pathlib import Path

WORD = "placeholder"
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
