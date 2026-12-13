"""One-line product review of being human.

A disappointed customer bit their cheek on toast on Tuesday; their mouth
has re-bitten that swollen spot 11 times since. The review closes with a
four-star rating that collides with the complaint: renewing anyway.
"""

import os

ENTRY = (
    "I bit my cheek on toast Tuesday; my mouth has re-bitten that "
    "swollen spot 11 times since, yet here I am renewing anyway: "
    "★★★★☆"
)


def check_shape(line: str) -> None:
    """Reject anything that is not one sentence closing with a rating."""
    if not 1 <= len(line) <= 180 or "\n" in line:
        raise ValueError("entry must be one line of 1-180 characters")
    if len(line.split()) > 25:
        raise ValueError("entry must be 25 words or fewer")
    if not line.endswith("★★★★☆"):
        raise ValueError("review must close with its star rating")
    if line.count("★") != 4 or line.count("☆") != 1:
        raise ValueError("rating must be exactly four of five stars")
    if line.count(".") or line.count("!") or line.count("?"):
        raise ValueError("review must be a single sentence")


def main() -> None:
    check_shape(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
