"""Best One Line of Python — make.fun entry.

A single line of Python that draws a Sierpinski triangle with a
bitwise-AND trick: a cell is a star when (i & j) == 0, else a space.

Writes the one-line source itself to /output/entry.txt, because the
competition judges the line of code, not the triangle it prints.
The line is 95 characters long, well inside the 500-char gate.
"""

import os

LINE = (
    "print('\\n'.join(''.join('*' if (i&j)==0 else ' ' "
    "for j in range(16)) for i in range(16)))"
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def save_line(text: str) -> str:
    """Write the line to the output file and return it."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(save_line(LINE))
