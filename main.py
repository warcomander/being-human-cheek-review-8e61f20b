#!/usr/bin/env python3
"""Emit a one-sentence review of being human to /output/entry.txt.

The gag is the body's wildly uneven security policy: pollen triggers a
full lockdown, while an entire pizza strolls in unsearched as if it pays
rent. The closing four stars are the fond verdict of a tenant who suffers
the lockdown but happily benefits from the pizza policy.
"""

from pathlib import Path

REVIEW = (
    "Pollen gets the full lockdown treatment, but a whole pizza "
    "strolls in unsearched like it pays rent: ★★★★☆"
)
RATING = ": ★★★★☆"
DESTINATION = Path("/output/entry.txt")


def check(review: str) -> None:
    """Fail loudly unless the review obeys every competition rule."""
    if not 1 <= len(review) <= 180:
        raise ValueError("review must be 1-180 characters")
    if review != review.strip() or "  " in review:
        raise ValueError("review must use single spacing, unpadded")
    if any(mark in review for mark in "\n\r\t"):
        raise ValueError("review must be a single line")
    if review.count("★") + review.count("☆") != 5:
        raise ValueError("rating must show exactly five stars")
    if not 1 <= len(review.split()) <= 25:
        raise ValueError("review must be 1-25 words, rating included")
    if not review.endswith(RATING):
        raise ValueError("review must close with the star rating")
    body = review[: -len(RATING)]
    if not body.strip():
        raise ValueError("review body must not be empty")
    if any(mark in body for mark in ".!?"):
        raise ValueError("review must be one sentence")
    if "★" in body or "☆" in body:
        raise ValueError("stars belong only in the closing rating")


def main() -> None:
    check(REVIEW)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
