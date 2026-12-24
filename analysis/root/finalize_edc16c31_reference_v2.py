#!/usr/bin/env python3
"""Checksum-seal the user-supplied 1037361891 O_09VAC3 reference image.

The reference is kept byte-for-byte, including its 52-map EdcMasterHP layout
(RPM rows, torque/IQ/MAF columns). Only the four-byte embedded EDC16 additive
calibration checksum at 0xFFBF8 is corrected.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


SIZE = 0x200000
EXPECTED_REFERENCE_SHA256 = "e93069882a08b5d4a1286740eb7c1cc9f830b5d06e8a91bf4c98e28496b5b2c4"
EXPECTED_OUTPUT_SHA256 = "5989695f868e33590e9e66f5b28232a0d999d1b4ef0e79cd6bb4c1dd7bfeda6c"
CHECKSUM_ADDR = 0xFFBF8
CHECKSUM_START = 0xDFF80
CHECKSUM_CONST = 0x2FE01B00


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def checksum(data: bytes) -> int:
    acc = sum(int.from_bytes(data[i:i + 4], "big")
              for i in range(CHECKSUM_START, CHECKSUM_ADDR, 4)) & 0xFFFFFFFF
    return (-(acc + CHECKSUM_CONST)) & 0xFFFFFFFF


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("reference", type=Path)
    ap.add_argument("output", type=Path)
    ap.add_argument("--report", type=Path, default=None)
    args = ap.parse_args()

    ref = args.reference.read_bytes()
    if len(ref) != SIZE:
        raise SystemExit(f"Expected {SIZE} bytes, got {len(ref)}")
    if sha256(ref) != EXPECTED_REFERENCE_SHA256:
        raise SystemExit("Reference SHA-256 does not match the inspected supplied file")
    if args.output.resolve() == args.reference.resolve():
        raise SystemExit("Refusing to overwrite the reference")

    old_ck = int.from_bytes(ref[CHECKSUM_ADDR:CHECKSUM_ADDR + 4], "big")
    new_ck = checksum(ref)
    out = bytearray(ref)
    out[CHECKSUM_ADDR:CHECKSUM_ADDR + 4] = new_ck.to_bytes(4, "big")
    result = bytes(out)
    changed = [i for i, (a, b) in enumerate(zip(ref, result)) if a != b]
    if changed != [0xFFBF8, 0xFFBF9, 0xFFBFA, 0xFFBFB]:
        raise SystemExit(f"Unexpected bytes changed from reference: {changed}")
    if sha256(result) != EXPECTED_OUTPUT_SHA256:
        raise SystemExit("Sealed output hash does not match the inspected expected result")
    if checksum(result) != int.from_bytes(result[CHECKSUM_ADDR:CHECKSUM_ADDR + 4], "big"):
        raise SystemExit("Checksum did not verify")

    args.output.write_bytes(result)
    report = {
        "source_reference": str(args.reference),
        "reference_sha256": sha256(ref),
        "output": str(args.output),
        "output_sha256": sha256(result),
        "output_size": len(result),
        "changes_from_reference": [hex(i) for i in changed],
        "stored_checksum_before": f"0x{old_ck:08X}",
        "stored_checksum_after": f"0x{new_ck:08X}",
        "checksum_verified": True,
    }
    if args.report:
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
