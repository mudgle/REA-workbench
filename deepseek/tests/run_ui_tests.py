#!/usr/bin/env python3
"""Run the suite's headless-browser regression tests over a loopback server.

The tests need the local `originals/` and `dump/` firmware fixtures, which are
deliberately not part of the public repository. Exit code 2 means fixtures are
missing; 0 means every test printed RESULT: PASS.
"""
import argparse
import functools
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def find_chrome(explicit=None):
    candidates = [explicit] if explicit else []
    candidates += [os.environ.get("CHROME_BIN"), shutil.which("google-chrome"),
                   shutil.which("google-chrome-stable"), shutil.which("chromium"),
                   shutil.which("chromium-browser"),
                   r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                   r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"]
    for p in candidates:
        if p and Path(p).is_file():
            return str(p)
    raise SystemExit("Chrome not found; set CHROME_BIN or pass --chrome")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[1]),
                    help="deepseek root containing suite/, originals/ and dump/")
    ap.add_argument("--chrome")
    ap.add_argument("--timeout", type=int, default=120)
    args = ap.parse_args()
    root = Path(args.root).resolve()
    suite = root / "suite"
    tests = sorted(p.name for p in suite.glob("*_ui_test.html"))
    if not tests:
        raise SystemExit("no *_ui_test.html files in " + str(suite))
    needed = [root / "originals" / "test_019DF_1037360018.bin",
              root / "originals" / "test_019CC_1037354372.bin"]
    if not all(p.is_file() for p in needed):
        print("SKIP: local firmware fixtures (originals/ and dump/) are not present")
        return 2
    chrome = find_chrome(args.chrome)
    handler = functools.partial(QuietHandler, directory=str(root))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    failed = []
    try:
        for name in tests:
            with tempfile.TemporaryDirectory(prefix="edc_chrome_") as profile:
                cmd = [chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
                       "--disable-extensions", "--no-first-run",
                       "--user-data-dir=" + profile,
                       "--virtual-time-budget=45000", "--dump-dom",
                       "http://127.0.0.1:%d/suite/%s" % (port, name)]
                try:
                    cp = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                        text=True, errors="replace", timeout=args.timeout)
                    dom = cp.stdout
                    chrome_err = cp.stderr
                except subprocess.TimeoutExpired:
                    print("TIMEOUT " + name)
                    failed.append(name)
                    continue
            m = re.search(r'<pre id="out">(.*?)</pre>', dom, re.S)
            out = html.unescape(m.group(1)) if m else ""
            result = next((line.strip() for line in out.splitlines() if "RESULT:" in line), "NO RESULT")
            print("%s -> %s" % (name, result))
            if result != "RESULT: PASS":
                failed.append(name)
                if not m:
                    print("  no <pre id='out'> in browser output")
                print("  --- test output tail ---")
                print("\n".join("  " + line for line in out.splitlines()[-18:]))
                print("  -----------------------")
    finally:
        server.shutdown()
        server.server_close()
    if failed:
        print("FAILED: " + ", ".join(failed))
        return 1
    print("ALL %d UI TESTS PASSED" % len(tests))
    return 0


if __name__ == "__main__":
    sys.exit(main())
