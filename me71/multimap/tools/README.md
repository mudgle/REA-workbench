# Checksum and build tooling

External tools already exist in this workspace â€” nothing to install. The three `mm_*.py` scripts are this
project's pipeline and live in `scripts/`.

| tool | path | purpose |
|---|---|---|
| `mm_locate.py` | `scripts/mm_locate.py` | derive the hook map for any ME7.1 image (WP1) |
| `mm_audit_far.py` | `scripts/mm_audit_far.py` | far-path census: EXTP registers, page constants, per-helper page registers |
| `mm_build.py` | `scripts/mm_build.py` | build a bank image: clone banks, redirect the 579 page constants, **seal** |
| `mm_seal.py` | `scripts/mm_seal.py` | deterministic sealer from the master's 74-record checksum map |
| `mm_verify.py` | `scripts/mm_verify.py` | audit a built image (banks, redirects, checksums, diff whitelist) |
| `me7sum` | `C:\REA\me71\tools\me7sum\me7sum.exe` | **map source** (`-r`) and verifier for uncloned images; cannot seal a cloned-block image |
| `ME7Check` | `C:\REA\me71\tools\me7sum\ME7Check.exe` | verify an image the way the ECU does (blocks, page ends, main pair) â€” **the release gate** |
| `me7info` | `C:\REA\me71\tools\me7logger\me7-logger-0.1.1-windows-amd64\me7info.exe` | generate map definitions from an image (used for `defs/8D0907551L.*`) |

## Use

```powershell
cd C:\REA\me71\multimap

# 0. prove the checksum model against the clean master (must print RESULT: PASS)
python tools\scripts\mm_seal.py --map out\checksums.json --self-test --master ..\definition\4B0907551G-350241-original.bin

# 1. build + seal an image
python tools\scripts\mm_build.py --master ..\definition\4B0907551G-350241-original.bin `
    --bank2 ..\gen\4B0907551G-350241-stage1.bin --bank3 <car-read stage1> `
    --delta 0x1E --out out\mm_bank2.bin

# 2. structural + checksum audit
python tools\scripts\mm_verify.py ..\definition\4B0907551G-350241-original.bin out\mm_bank2.bin 0x1E

# 3. the ECU's own-style verification
C:\REA\me71\tools\me7sum\ME7Check.exe out\mm_bank2.bin
```

## `me7sum` cannot seal these images â€” on purpose

`me7sum` locates the checksum descriptors by pattern-searching the image and requires exactly one candidate.
68 of the 74 checksum fields of this software live in the calibration block, so cloning the block makes every
descriptor ambiguous and `me7sum` aborts (`... UNDEFINED`) without writing. `mm_seal.py` uses a 74-record map
derived from the **unmodified master** and stamps the image deterministically; it self-tests by reproducing
every record of the master. Details: [`../SEALING.md`](../SEALING.md).

`me7sum` remains useful for two things: generating the record map (`me7sum -r report.txt master.bin`) and
verifying images that contain **no** cloned calibration block.

## Gate for every build

1. `mm_seal --self-test` on the master passes.
2. `mm_build.py` builds and seals (it refuses to write on a non-converged or mismatching seal).
3. `mm_verify.py` passes all six checks (identity, banks, 579 page redirects, checksum-pointer safety, 74 checksums, diff whitelist).
4. `ME7Check.exe` reports "No errors found".
5. Byte-diff against the master shows only: banks, redirected page constants, mapped checksum fields (and stubs in `--mode stub`).

If step 3 or 4 fails, the image is not bench-eligible. No exceptions â€” an unsealed ME7 image does not start.

