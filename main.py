#!/usr/bin/env python3
"""A one-line review of being human, written to /output/entry.txt.

The joke: a chipped tooth turns the tongue into an unpaid quality-control
inspector. It returns to the same defect some 200 times a day, checking
whether the damage has changed, even though the product — the human body —
comes with no returns desk and no replacement unit. The four-star rating
says the experience is oddly good despite the flaw nobody can send back.
"""

from pathlib import Path

ENTRY = (
    "My tongue has inspected the same chipped tooth 200 times today, "
    "like quality control for a product nobody can return: ★★★★☆"
)

RATING = "★★★★☆"
RATING_SUFFIX = f": {RATING}"
OUTPUT_PATH = Path("/output/entry.txt")

MAX_CHARACTERS = 180
MAX_WORDS = 25
SENTENCE_ENDERS = ".!?"


def validate_entry(entry: str) -> None:
    """Raise ValueError unless *entry* satisfies every format rule.

    Rules enforced:
    - between 1 and 180 characters long;
    - a single line (no newline or carriage-return characters);
    - at most 25 whitespace-separated words, rating token included;
    - one sentence: the body contains no '.', '!' or '?';
    - closed by exactly the rating '★★★★☆' after ': '.
    """
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARACTERS} characters, got {len(entry)}"
        )

    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")

    # Reject padding and irregular spacing that would otherwise slip past
    # the length/word checks and alter the one-line presentation.
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\t" in entry or "  " in entry:
        raise ValueError("entry must use single spaces between words")

    words = entry.split()
    if not words:
        raise ValueError("entry must not be blank")
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry must be at most {MAX_WORDS} words, got {len(words)}")

    if not entry.endswith(RATING_SUFFIX):
        raise ValueError(f"entry must end with {RATING_SUFFIX!r}")

    body = entry[: -len(RATING_SUFFIX)]
    if not body.strip():
        raise ValueError("entry body must not be empty")

    for mark in SENTENCE_ENDERS:
        if mark in body:
            raise ValueError(
                f"entry must be one sentence; body contains {mark!r}"
            )

    if "★" in body or "☆" in body:
        raise ValueError("rating stars may appear only in the closing rating")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
