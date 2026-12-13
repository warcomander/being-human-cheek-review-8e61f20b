"""Emit a one-line review of being human.

The review is a tiny field report from inside a mouth: one careless
bite turns a cheek into a place the teeth keep returning to, as if
pain were collecting loyalty points. The program validates the line
against the competition limits before writing it anywhere, so a bad
edit fails loudly instead of producing a malformed entry.
"""

import os

ENTRY = (
    "One cheek bite on Carol's toast Tuesday and my teeth have "
    "revisited that swollen spot 11 times, apparently as a loyalty "
    "program: ★★★★☆"
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARACTERS = 180
MAX_WORDS = 25
FULL_STAR = "★"
EMPTY_STAR = "☆"
RATING_LENGTH = 5
EXPECTED_FULL_STARS = 4
EXPECTED_EMPTY_STARS = 1
SENTENCE_ENDERS = (".", "!", "?")


def validate(text):
    """Check the entry against every stated format rule."""
    if not text or not text.strip():
        raise SystemExit("entry must not be empty")
    if text != text.strip():
        raise SystemExit("entry must not have surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must fit on a single line")
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise SystemExit(
            f"entry must be 1-{MAX_CHARACTERS} characters, got {len(text)}"
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise SystemExit(
            f"entry must be at most {MAX_WORDS} words, got {len(words)}"
        )
    rating = text[-RATING_LENGTH:]
    if len(rating) != RATING_LENGTH or any(
        symbol not in (FULL_STAR, EMPTY_STAR) for symbol in rating
    ):
        raise SystemExit("entry must end with a five-star rating")
    if rating.count(FULL_STAR) != EXPECTED_FULL_STARS:
        raise SystemExit("rating must contain exactly four full stars")
    if rating.count(EMPTY_STAR) != EXPECTED_EMPTY_STARS:
        raise SystemExit("rating must contain exactly one empty star")
    body = text[:-RATING_LENGTH]
    if any(ender in body for ender in SENTENCE_ENDERS):
        raise SystemExit("entry body must be a single sentence")
    if not body.endswith(": "):
        raise SystemExit("rating must follow the review after ': '")
    if rating != FULL_STAR * EXPECTED_FULL_STARS + EMPTY_STAR:
        raise SystemExit("full stars must come before the empty star")
    if len(body.split()) < 2:
        raise SystemExit("entry body must contain at least two words")
    return text


def render(text):
    """Return the exact bytes-ready text for the output file."""
    return validate(text) + "\n"


def main():
    """Validate the review, then write it to the output path."""
    rendered = render(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(rendered)


if __name__ == "__main__":
    main()
