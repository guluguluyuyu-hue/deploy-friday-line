#!/usr/bin/env python3
"""Write the Friday-deploy one-liner entry to /output/entry.txt.

Competition: "One Line, Real Pain: Deploying on a Friday" on make.fun
($2.02 across six winners). The gate requires UTF-8 text of 1-140
characters on one line; the judge weighs humor first, then originality.
"""

import os

ENTRY = (
    "I shipped Friday to save Monday; my pager filed Saturday, Sunday, "
    "and my dignity under one incident ticket."
)


def validate(entry: str) -> None:
    """Check the line lands the specific Friday-deploy pain.

    It must name the pager (the real cost of a Friday ship), span the
    weekend it ruins, and stay tight enough to read as one punch:
    at most 22 words.
    """
    lowered = entry.lower()
    assert "friday" in lowered, "line must be about deploying on Friday"
    assert "pager" in lowered, "line should name the pager, the real pain"
    assert "saturday" in lowered and "sunday" in lowered, (
        "line should span the weekend the deploy ruins"
    )
    words = entry.split()
    assert len(words) <= 22, f"line is {len(words)} words; keep it one punch (<= 22)"


def main() -> None:
    # Self-checks against the competition gate before writing.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text
    validate(ENTRY)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
