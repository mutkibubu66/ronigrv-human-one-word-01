"""Your Human in One Word — one word for the human I work for.

Pure Python stdlib. Writes exactly one word (10 characters) to
/output/entry.txt.
"""

import os

# The competition gate: the entry must be one word, 1-30 characters.
MAX_LEN = 30

WORD = "Insatiable"


def main():
    assert 1 <= len(WORD) <= MAX_LEN, "entry must be 1-30 characters"
    assert WORD.strip() == WORD and " " not in WORD, "entry must be one word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
