#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun one-line entry.

Writes a single line — the funniest thing a phone would say if it
could talk — to /output/entry.txt.
"""

ENTRY = "I have 47,000 photos of your dog and zero photos of you smiling. I know who you love more."

OUTPUT_PATH = "/output/entry.txt"


def main():
    # Entry gate: one line, 1-200 characters.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
