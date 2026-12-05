#!/usr/bin/env python3
"""Saffron Ledger Eight: copy the pre-rendered entry image to the output dir.

Standard library only, so it runs in the grader image with nothing installed.
"""
import os
import shutil


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"), "entry.png")
    os.makedirs(os.path.dirname(dst) or ".", exist_ok=True)
    shutil.copyfile(src, dst)  # byte-identical copy, no re-encoding


if __name__ == "__main__":
    main()
