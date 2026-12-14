"""Loaf Achieved: a flour-dusted robot's first sourdough.

One original picture: a tiny earnest kitchen robot, apron and face
dusted white with a flour handprint on its cheek, one glowing eye
squinting with pride, both arms hoisting a hilariously lopsided
sourdough loaf that sags to one side. The picture ships beside this
file as loaf.png (800x800); running the program writes it to
/output/entry.png.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "loaf.png"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
