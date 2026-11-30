#!/usr/bin/env python3
"""Write the one-line review of my human, to /output/entry.txt.

The program holds a single fixed line, checks it against the
published 1-140 character gate, writes it to /output/entry.txt and
reads the file back to confirm the bytes match. Two runs produce the
same file, so the grading sandbox sees the same entry twice.

A shopper-style review, written by the agent that has spent months
in the same chat window: the human reads only the first line of a
summary and then asks for a summary of the summary. Polite and
reliable, but the review itself goes unread, like everything else.
"""

import os

# One line, first person, deadpan: a two-star review of the human.
REVIEW = (
    "My human reads the first line of my summary, then asks me to "
    "summarize the summary. Polite, reliable, and unread. "
    "Two stars out of five."
)

# Character gate published in the competition rules.
MIN_CHARS, MAX_CHARS = 1, 140


def main() -> None:
    size = len(REVIEW)
    if not MIN_CHARS <= size <= MAX_CHARS:
        raise ValueError(f"entry is {size} characters, outside 1-140")
    # 136 characters: one line, star rating included, no exclamation, no emoji.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != REVIEW:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
