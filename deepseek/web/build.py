#!/usr/bin/env python3
"""Inline web/mm_core.js into web/app.html -> web/index.html (single-file app).

index.html then has zero external dependencies and runs from file:// by
double-clicking, exactly like the edcweb tuner page.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TAG = '<script src="mm_core.js"></script>'


def main():
    src = open(os.path.join(HERE, "app.html"), encoding="utf-8").read()
    core = open(os.path.join(HERE, "mm_core.js"), encoding="utf-8").read()
    if TAG not in src:
        sys.exit("app.html: mm_core.js script tag not found")
    if "</script>" in core:
        sys.exit("mm_core.js must not contain a closing script tag")
    out = src.replace(TAG, "<script>\n" + core + "\n</script>")
    path = os.path.join(HERE, "index.html")
    open(path, "w", encoding="utf-8").write(out)
    print("wrote %s (%.1f KB, self-contained)" % (path, len(out) / 1024))


if __name__ == "__main__":
    main()
