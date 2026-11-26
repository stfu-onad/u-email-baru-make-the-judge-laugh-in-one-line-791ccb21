#!/usr/bin/env python3
"""Make the Judge Laugh in One Line entry.

Writes one funny line, any topic, to /output/entry.txt. The gate
requires UTF-8 text of 1 to 200 characters, a single line, not only
white space. Angle: confiding in a device that files everything —
the secret becomes a shopping list.
Revised: swapped "told" framing so the reply itself is the punchline.
"""

import os

LINE = (
    "I told my smart speaker a secret and it replied, 'I've added "
    "that to your permanent record — and your shopping list.'"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-200")
    if LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("line must be a single line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
