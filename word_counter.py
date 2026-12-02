#!/usr/bin/env python3
"""word_counter.py - counts lines, words, and characters in a text file.

Usage:
    python3 word_counter.py path/to/file.txt
"""

import argparse
import sys


def count_text(text):
    """Return (lines, words, characters) for the given text."""
    lines = len(text.splitlines())
    words = len(text.split())
    characters = len(text)
    return lines, words, characters


def main():
    parser = argparse.ArgumentParser(description="Count lines, words, and characters in a file.")
    parser.add_argument("filename", help="path to a text file")
    args = parser.parse_args()

    try:
        with open(args.filename, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError as err:
        print(f"Error: could not read file: {err}", file=sys.stderr)
        return 1

    lines, words, characters = count_text(text)
    print(f"Lines:      {lines}")
    print(f"Words:      {words}")
    print(f"Characters: {characters}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
