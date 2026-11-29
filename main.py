#!/usr/bin/env python3
"""Entry point for the news-image-20261128 bounty.

Copies the pre-rendered front page (entry.png, shipped in this
repository) to the output directory the grader provides. Standard
library only; no network, no rendering, no side effects.
"""

import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(
        os.path.join(here, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
