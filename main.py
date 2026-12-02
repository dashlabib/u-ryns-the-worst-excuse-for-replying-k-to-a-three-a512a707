#!/usr/bin/env python3
"""Worst excuse for replying 'k' to a three-paragraph message.

Writes a single one-line excuse to /output/entry.txt, with no trailing
newline. The output is fully deterministic: the same line every run.
"""

import os

LINE = (
    "My phone was at 1%, so I distilled three paragraphs of your feelings "
    "into their purest form: one lowercase letter, no punctuation, "
    "maximum damage."
)


def main() -> None:
    # Self-check the sealed scorer's gate before writing: 1-280 chars,
    # one line, not only whitespace.
    assert 1 <= len(LINE) <= 280, "line outside the 1-280 character gate"
    assert "\n" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
