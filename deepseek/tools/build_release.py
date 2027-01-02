#!/usr/bin/env python3
"""Build, test and package the current EDC15P web suite.

Outputs (tracked by the public repo):
  deepseek/release/edc-suite-latest-site.zip  - host-ready runtime only
  deepseek/release/edc-suite-latest-full.zip  - runtime + sources, tests, docs
  deepseek/release/edc-suite-latest-site.sha256

The UI suites need local firmware fixtures. If they are absent the script
reports that clearly unless --require-fixtures is given.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT / "suite"
RELEASE = ROOT / "release"
RUNTIME = [
    "index.html", "edc15defs.js", "lookup.js", "mapsigs.js", "extras.js",
    "xray_msgcat.js", "xray_stock.js", "xray.js", "xray_refs.js", "forensics.js",
    "vendor_multimap.js", "LICENSE", "README.md",
    "third_party/README.md",
    "third_party/vagedc15logger/LICENSE",
    "third_party/vagedc15logger/message_numbers.txt",
    "third_party/vagedc15logger-patcher/LICENSE",
]
SCREENSHOTS = [
    "suite_stage1.png", "suite_maps.png", "suite_dtc.png", "suite_tools.png", "ui.png",
    "xray_tab.png", "suite_mm_inputs.png",
]


def run(cmd, env=None):
    print("+ " + " ".join(str(c) for c in cmd))
    subprocess.run([str(c) for c in cmd], cwd=str(ROOT), env=env, check=True)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def add_bytes(z, name, data):
    zi = ZipInfo(name)
    zi.compress_type = ZIP_DEFLATED
    z.writestr(zi, data)


def site_entries():
    for rel in RUNTIME:
        p = SUITE / rel
        if not p.is_file():
            raise SystemExit("missing runtime file: " + str(p))
        yield rel, p.read_bytes()
    for name in SCREENSHOTS:
        p = ROOT / "docs" / name
        if not p.is_file():
            raise SystemExit("missing README screenshot: " + str(p))
        yield "docs/" + name, p.read_bytes()


def make_site_zip(path):
    entries = list(site_entries())
    sums = "".join(digest(data) + "  " + rel + "\n" for rel, data in entries)
    with ZipFile(path, "w", ZIP_DEFLATED, compresslevel=9) as z:
        for rel, data in entries:
            add_bytes(z, rel, data)
        add_bytes(z, "SHA256SUMS.txt", sums.encode("utf-8"))


def make_full_zip(path):
    entries = list(site_entries())
    with ZipFile(path, "w", ZIP_DEFLATED, compresslevel=9) as z:
        for rel, data in entries:
            add_bytes(z, rel, data)
        # Source and tests needed to rebuild/verify the shipped app.
        for src_dir, prefix in [(SUITE, "source"), (ROOT / "tests", "tests")]:
            for p in sorted(src_dir.rglob("*")):
                if not p.is_file() or "__pycache__" in p.parts or p.suffix == ".pyc":
                    continue
                rel = prefix + "/" + p.relative_to(src_dir).as_posix()
                add_bytes(z, rel, p.read_bytes())
        add_bytes(z, "README.deepseek.md", (ROOT / "README.md").read_bytes())
        info = {
            "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
            "runtime": RUNTIME,
            "screenshots": SCREENSHOTS,
            "suite_sha256": digest((SUITE / "index.html").read_bytes()),
        }
        add_bytes(z, "release-info.json", json.dumps(info, indent=2).encode("utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-build", action="store_true")
    ap.add_argument("--skip-tests", action="store_true")
    ap.add_argument("--require-fixtures", action="store_true")
    ap.add_argument("--only-site", action="store_true", help="don't rebuild the full source archive")
    args = ap.parse_args()
    if not args.skip_build:
        run([sys.executable, SUITE / "build.py"])
    if not args.skip_tests:
        node = os.environ.get("NODE_BIN") or shutil.which("node")
        if not node:
            raise SystemExit("node not found; set NODE_BIN or pass --skip-tests")
        run([node, ROOT / "tests" / "suite_test.js"])
        rc = subprocess.run([sys.executable, ROOT / "tests" / "run_ui_tests.py"],
                            cwd=str(ROOT)).returncode
        if rc == 2:
            print("WARNING: browser tests skipped — firmware fixtures are not present")
            if args.require_fixtures:
                raise SystemExit(2)
        elif rc:
            raise SystemExit(rc)
    RELEASE.mkdir(parents=True, exist_ok=True)
    site = RELEASE / "edc-suite-latest-site.zip"
    make_site_zip(site)
    (RELEASE / "edc-suite-latest-site.sha256").write_text(
        digest(site.read_bytes()) + "  " + site.name + "\n", encoding="utf-8")
    print("wrote", site, site.stat().st_size, "bytes", digest(site.read_bytes()))
    if not args.only_site:
        full = RELEASE / "edc-suite-latest-full.zip"
        make_full_zip(full)
        print("wrote", full, full.stat().st_size, "bytes", digest(full.read_bytes()))


if __name__ == "__main__":
    main()
