#!/usr/bin/env python3
"""Copy the rendered front page to /output/entry.png."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")


def main():
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    print("Wrote", DEST)


if __name__ == "__main__":
    main()
