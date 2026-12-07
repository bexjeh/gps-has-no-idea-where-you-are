"""Entry for make.fun: The GPS Has No Idea Where You Are.

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt (1-200 chars, UTF-8).
Standard library only.
"""

import os

LINE = "In 200 metres, turn left onto the road that does not exist. I believe in us."


def main():
    # Gate self-check: the sealed scorer accepts 1-200 UTF-8 chars only.
    assert 1 <= len(LINE) <= 200, "entry line outside the 1-200 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
