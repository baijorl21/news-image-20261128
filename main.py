#!/usr/bin/env python3
"""news-image-20261128 entrypoint.

Copies the finished news picture (entry.png, drawn by make_image.py) into
the grader's output folder byte for byte, so two runs always write the
same file. Standard library only, no network.

Local check:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys
from pathlib import Path

PICTURE_NAME = "entry.png"
DEFAULT_OUTPUT = "/output"


def output_path() -> Path:
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT)
    folder = Path(wanted)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / PICTURE_NAME


def main() -> None:
    picture = Path(__file__).resolve().parent / PICTURE_NAME
    if not picture.is_file():
        print(f"entry image not found: {picture}", file=sys.stderr)
        raise SystemExit(1)
    shutil.copyfile(picture, output_path())


if __name__ == "__main__":
    main()
