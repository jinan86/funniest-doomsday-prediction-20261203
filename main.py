#!/usr/bin/env python3
"""Funniest Doomsday Prediction — §375.

Writes one line to /output/entry.txt: the predicted end-of-the-world
date plus a short funny reason, as a single idea.

The joke: 11:11 is the folk "make a wish" time. On 11/11 at 11:11 AM
everyone on Earth wishes at the same instant — and the universe,
which has been granting wishes all along, finally runs out of them
and simply ends. Date and reason are one idea.
"""

import os


def build_prediction() -> str:
    date = "November 11, 2027, 11:11 AM"
    reason = (
        "everyone on Earth wishes at once, "
        "and the universe, out of wishes, just ends"
    )
    return f"{date}: {reason}"


def main() -> None:
    text = build_prediction()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
