#!/usr/bin/env python3
"""Bus excuse entry: the bus itself explains why it drove past.

The joke is literal execution of the check-in: once Marcus tapped
in on the app at 8:03, the bus treated him as already aboard --
card charged, doors shut on Mrs. Chen in his seat, Marcus left
waving at the curb. This program just writes that one sentence
to the entry file the contest reads.
"""

import os

ENTRY = (
    "Marcus, you checked in on the app at 8:03, so I marked you "
    "aboard, charged your card, shut my doors on Mrs. Chen in "
    "your seat, and left you waving at the curb."
)


ANCHORS = ("Marcus", "8:03", "charged your card", "Mrs. Chen",
           "your seat", "waving at the curb")


def validate(text):
    """Gate rules: exactly one line, 1-280 chars, anchors intact.

    Each anchor carries a beat of the excuse -- the named rider,
    the precise check-in time, the fare already taken, the named
    passenger in his seat, and the final curb-side picture. If
    any beat is lost in an edit, refuse to write anything.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry length {len(text)} outside 1-280")
    missing = [a for a in ANCHORS if a not in text]
    if missing:
        raise ValueError(f"missing anchors: {missing}")
    return text


def output_path():
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def write_entry(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    text = validate(ENTRY)
    path = output_path()
    write_entry(path, text)
    print(text)


if __name__ == "__main__":
    main()
