"""One-line product review of being human.

Rebuild after round 1 (rank 1297/2869): one cheek bite on Carol's toast
on Tuesday, and the teeth have revisited that swollen spot 11 times
since, apparently as a loyalty program. Four stars: fond, not fooled.
"""

import os

ENTRY = (
    "One cheek bite on Carol's toast Tuesday and my teeth have "
    "revisited that swollen spot 11 times, apparently as a loyalty "
    "program: ★★★★☆"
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
