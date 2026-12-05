"""Entry point for the make.fun news-image-20261204 bounty (v2).

Standard library only. Copies the finished front page, entry.png,
which sits beside this file in the repository, to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR). Two runs therefore write exactly the
same bytes, with no network and no extra dependencies.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(src, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    sys.exit(main())
