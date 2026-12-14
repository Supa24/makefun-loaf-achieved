"""Loaf Achieved: a flour-dusted robot's first sourdough.

One original picture: a tiny earnest kitchen robot, apron and face
dusted white with a flour handprint on its cheek, one glowing eye
squinting with pride, both arms hoisting a hilariously lopsided
sourdough loaf that sags to one side. The picture ships beside this
file as loaf.png (800x800); running the program writes it to
/output/entry.png.
"""
import os
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "loaf.png"
    data = src.read_bytes()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("loaf.png is not a PNG")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
