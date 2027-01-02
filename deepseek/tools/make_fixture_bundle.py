#!/usr/bin/env python3
"""Create the private firmware-fixture archive used by hosted CI tests.

The public repo deliberately contains no ECU firmware. This script collects only
the local test fixtures referenced by the Node/browser suites and writes them
with `originals/` and `dump/` paths matching the local layout. Upload the ZIP to
private storage you control and put its direct URL in the repository secret
EDC15_FIXTURES_URL. Never commit the resulting archive.
"""
import argparse
import hashlib
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]


def add_bytes(z, name, data):
    zi = ZipInfo(name)
    zi.compress_type = ZIP_DEFLATED
    z.writestr(zi, data)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT.parent / "deliverables" / "edc15-ci-fixtures.zip"))
    args = ap.parse_args()
    texts = []
    for p in list((ROOT / "tests").glob("*")) + list((ROOT / "suite").glob("*_test.html")):
        if p.is_file():
            texts.append(p.read_text(encoding="utf-8", errors="ignore"))
    names = set()
    for text in texts:
        # File names may contain spaces (one original has a long descriptive name).
        for m in re.finditer(r"([^\"'`\n\r<>]+?\.(?:bin|Original))", text, re.I):
            names.add(re.split(r"[/\\]", m.group(1))[-1])
    selected = []
    for n in sorted(names):
        for d in ("originals", "dump"):
            p = ROOT / d / n
            if p.is_file():
                selected.append((d + "/" + n, p))
                break
    # Non-firmware definition packs read by tests/suite_test.js for the
    # Simos18 / EDC15M definition-parser coverage.
    for rel in ("re/assets/edcdefs/01_simos-sc8f90.edcdef",
                "re/assets/edcdefs/02_edc15m_4zb1379.edcdef",
                "re/assets/edcdefs/03_edc15m_7786887_bmwdde3.edcdef",
                "out/DF_3map.bin"):
        p = ROOT / rel
        if p.is_file() and all(r != rel for r, _ in selected):
            selected.append((rel, p))
    if not selected:
        raise SystemExit("no firmware fixtures found under originals/ or dump/")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sums = []
    with ZipFile(out, "w", ZIP_DEFLATED, compresslevel=6) as z:
        for rel, p in selected:
            data = p.read_bytes()
            add_bytes(z, rel, data)
            sums.append(hashlib.sha256(data).hexdigest() + "  " + rel)
        add_bytes(z, "SHA256SUMS.txt", ("\n".join(sums) + "\n").encode("utf-8"))
    print("wrote %s: %d fixtures, %d bytes" % (out, len(selected), out.stat().st_size))
    for rel, _ in selected:
        print("  " + rel)


if __name__ == "__main__":
    main()
