#!/usr/bin/env python3
"""Woven Stars — one line of Python that prints a woven star pattern.

Writes the single line of Python to /output/entry.txt. Stdlib only.
The line itself, run as written, prints a 41x21 woven pattern from
one modular-arithmetic test: (x*x + y*y) % 11 < 4.
"""
import os

LINE = "[print(''.join(' *'[(x*x+y*y)%11<4] for x in range(41))) for y in range(21)]"


def main():
    # Gate: one line of Python, 1-500 characters, no newline; it runs as written.
    assert 1 <= len(LINE) <= 500, len(LINE)
    assert "\n" not in LINE
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
