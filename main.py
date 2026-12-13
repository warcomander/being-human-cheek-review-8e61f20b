#!/usr/bin/env python3
"""Write a one-line review of being human to /output/entry.txt.

The joke: the immune system is wildly inconsistent security. One speck
of pollen is treated like a home invasion and triggers a full lockdown,
while an entire pizza -- by any measure the larger intruder -- is waved
through completely unsearched. Four stars: the overzealous guard is a
nuisance, but the pizza policy is excellent.
"""

from pathlib import Path

ENTRY = (
    "My immune system treats pollen like a home invasion but lets "
    "a whole pizza walk in completely unsearched: ★★★★☆"
)

RATING_SUFFIX = ": ★★★★☆"
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 180
MAX_WORDS = 25


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry obeys every format rule.

    The checks mirror the competition format exactly, so a malformed
    entry fails loudly here instead of being graded as invalid.
    """
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError("entry must be 1-180 characters")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be one line with single spaces")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must not have padded spacing")
    words = entry.split()
    if not words or len(words) > MAX_WORDS:
        raise ValueError("entry must have 1-25 words, rating included")
    if not entry.endswith(RATING_SUFFIX):
        raise ValueError("entry must close with the star rating")
    body = entry[: -len(RATING_SUFFIX)]
    if not body.strip():
        raise ValueError("entry body must not be empty")
    for mark in ".!?":
        if mark in body:
            raise ValueError("entry must be a single sentence")
    if "★" in body or "☆" in body:
        raise ValueError("stars belong only in the closing rating")


def main():
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
