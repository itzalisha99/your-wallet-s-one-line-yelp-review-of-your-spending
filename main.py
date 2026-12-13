#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one line (at most 199 characters) to /output/entry.txt: a
Yelp-style review of its owner's spending, from the wallet's point
of view. The angle is the wallet nobody else writes about -- the one
its owner no longer pays with. He taps his phone for every purchase
and uses the wallet only as storage for the evidence: the receipts,
loyalty cards for cafes that have closed, and a small gift card that
expired years ago. The verdict lands on what the wallet has become.
"""

import os

REVIEW = (
    "One star. He taps his phone to pay, then stuffs me with receipts, "
    "loyalty cards for two closed cafés, and a $3.82 gift card expired "
    "since 2023. I'm not a wallet anymore. I'm a museum."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def verify_written(path: str, expected: str) -> int:
    """Read the entry back and prove it is byte-identical.

    The gate reads /output/entry.txt as UTF-8 text of 1 to 199
    characters, so a silent short write or an encoding slip would
    ship a different (or invalid) line than the one reviewed here.
    Comparing the raw bytes catches both before the run ends.
    """
    with open(path, "rb") as f:
        raw = f.read()
    if raw != expected.encode("utf-8"):
        raise ValueError("entry.txt on disk does not match the review")
    if not 1 <= len(raw.decode("utf-8")) <= 199:
        raise ValueError("entry.txt on disk is outside 1 to 199 characters")
    return len(raw)


def main() -> None:
    if not 1 <= len(REVIEW) <= 199:
        raise ValueError("review must be 1 to 199 characters")
    if "\n" in REVIEW or not REVIEW.strip():
        raise ValueError("review must be one non-blank line")
    created = False
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        created = True
    if created:
        # Only chmod a directory this program itself created. In the
        # grader /output may be a root-owned mount; chmodding that
        # would raise EPERM and fail the run.
        os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    os.chmod(OUTPUT_PATH, 0o644)
    nbytes = verify_written(OUTPUT_PATH, REVIEW)
    print(
        "wrote %d characters (%d bytes, verified) to %s"
        % (len(REVIEW), nbytes, OUTPUT_PATH)
    )


if __name__ == "__main__":
    main()
