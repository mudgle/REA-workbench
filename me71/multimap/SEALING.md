# Sealing the multimap image — root cause, fix, and evidence

**Status: resolved.** `out/mm_bank2.bin`, `out/mm_bank3.bin` and `out/mm_delta0.bin` are sealed and
`ME7Check` reports **"No errors found. File is OK."** on all three.

---

## 1. The symptom

After the builder placed the two 64 KiB calibration clones and redirected the 579 calibration page
constants, `me7sum` refused to write:

```
ERROR! Skipping Main Program Checksums.. UNDEFINED
ERROR! Skipping Multipoint Checksum Block... UNDEFINED
Page ends @0803c FIXED
*** ABORTING! 2 uncorrectable error(s) ***
```

The untouched master passes both tools, so the failure is specific to the patched image.

## 2. Root cause — the checksum tables live *inside* the calibration block

`me7sum` looks for the checksum descriptors by **byte-pattern searching the whole image** and requires
**exactly one** candidate for each of them. That assumption is false for this image once the calibration
block is cloned, because **68 of the 74 checksum fields are inside `0x810000–0x81FFFF`**:

| descriptor | CPU address | inside the block? |
|---|---|---|
| main program range table (16 B: two `start`/`end` pairs) | `0x81E39A` | **yes** |
| multipoint #1, 2 descriptors | `0x814224`, `0x814234` | **yes** |
| multipoint #2, 64 descriptors | `0x81FBD2–0x81FFD1` | **yes** |
| param-page word pair | `0x81B710` | **yes** |
| CRC32 lookup table (1 KiB, constant) | `0x81E3AA–0x81E7A9` | **yes** |
| MP#1 checksum pairs | `0x81422C`, `0x81423C` | **yes** |
| main program pair | `0x8FFFE0` | no (code area) |
| startup pair / page-ends / 3 × CRC32 block values | `0x808038`, `0x80803C`, `0x873C78/7E/84` | no |

Copying the block to `0x888000` and `0x898000` therefore puts a second copy of the descriptors at
`0x88E39A`, `0x8914224`, `0x88FBD2…`, and so on. Both searches then find more than one candidate:

* `FindMainProgramOffset()` — 16-byte needle `{0x800000, 0x80FBFF, 0x820000, 0x8FFFFF}`,
  `csum__vag-csum.c:513-528`: `found > 1` → no `main_checksum_offset` → **UNDEFINED**.
* `FindChecksumBlks(which=0)` — 4-byte needle `0x824000` (the first MP#1 block start, stored in the
  descriptor), `csum__common.c:391-416`: any second hit counts as a candidate block → `found > 1` → **UNDEFINED**.

Both errors are *refusals to guess*, not checksum mismatches. The ECU does not have this problem: it reads
its tables from fixed CPU addresses and never looks at the clone.

**The earlier bisection is consistent with this:** zeroing `0x81E300–0x81E400` in the copies removed one of
the two errors — that window contains the main program descriptor at `0x81E39A`. Zeroing the
`0x81FC00–0x81FFFF` window did nothing, because the descriptor is at `0x81E39A`, not there.

**The redirect was never the cause.** `analysis/seal_matrix.txt` shows the banks-only image (no redirects at all)
fails `me7sum` the same way, while a zero-filled 64 KiB region seals clean.

## 3. The fix — a deterministic sealer driven by the master's record map

`tools/scripts/mm_seal.py` does what `me7sum` would have done, but it takes the descriptor layout from the
**unmodified master**, where discovery is unambiguous:

1. `me7sum -r report_master.txt <master>` writes the complete record map: 74 records with their checksum
   locations and every data range they cover. It is saved as `out/checksums.json` and keyed to the master's
   MD5 (`2a4202b8…`, i.e. software `X22k6`).
2. Each record is recomputed on the image being sealed and stamped at the same offsets.
3. `--self-test` recomputes all records on the untouched master and requires every value to reproduce
   **exactly**; if the model were wrong, nothing would be sealed.

The algorithms are direct ports of `csum__common.c` / `csum__vag-csum.c`:

| record class | n | computation |
|---|---|---|
| word sums (all classes below) | 71 | 32-bit accumulator of little-endian 16-bit words over **every** data range of the record |
| `startup word pair` | 1 | `word[0x8000] + word[0xFFFE]` |
| `param page word pair` | 1 | `word[0x810000] + word[0x81FFFE]` |
| `page ends` | 1 | Σ over every 8 KiB page of `word[first] + word[last]`, pages `0x800000–0x80FFFF` and `0x820000–0x8FFFFF` |
| `background word sum` | 2 | `0x824000–0x82658D`, `0x814000–0x814243` |
| `main program word sum` | 1 | `0x800000–0x80FBFF` + `0x820000–0x8FFFFF` |
| `multipoint word sum` | 64 | 64 blocks of ≤16 KiB covering `0x800000–0x80FBFF`, `0x810000–0x88FBFF`, `0x890000–0x8FFFFF`; the two 1 KiB windows `0x80FC00–0x80FFFF` and `0x88FC00–0x88FFFF` are left out of MP coverage and are covered only by the main program sum |
| `CRC32 blocks` | 3 | `crc32()` (IEEE, seed 0) of `0x810002–0x813FFE`, `0x814252–0x817F4E`, `0x818192–0x81FBB0` |
| `CRC32 table` | 1 | constant 1 KiB lookup table — verified, never written |

Two details that matter:

* **Pair substitution.** When a record's own 8-byte checksum pair lies inside one of its data ranges, the
  inverse word is temporarily replaced by `~v` before summing, then restored — exactly `word_sum_subst()`.
  Consequence: a *consistent* pair contributes a constant `0x1FFFE` to its own range, so `v = S`, `iv = ~S` is
  a fixed point, and the sealer converges in three passes (it iterates and asserts convergence rather than
  assuming an order).
* **Nothing else is invented.** The sealer only writes the 74 mapped fields. Everything else in the image is
  the builder's output, and the diff against the master is checked against a whitelist in `mm_verify.py`.

## 4. Validation

| test | result |
|---|---|
| model self-test: reproduce all records on the untouched master | **73/73 computed records match, PASS** |
| idempotence: seal the clean master | output **byte-identical** to the master |
| negative test: flip 1 byte in a bank, then verify | **71/74 records verify, RESULT: FAIL** — the gate is not vacuous |
| `mm_bank2.bin` (delta `+0x1E`) | `ME7Check`: No errors found · `mm_verify`: 74/74 checksums, 0 bytes outside whitelist, PASS |
| `mm_bank3.bin` (delta `+0x22`) | same, PASS |
| `mm_delta0.bin` (delta 0, neutral) | same, PASS |

Sealing matrix (`analysis/seal_matrix.txt`, delta `+0x1E`):

| variant | `ME7Check` | `me7sum` |
|---|---|---|
| banks only, no redirects | PASS | fails (UNDEFINED) |
| redirects only, no banks | PASS | fails |
| banks + redirects | PASS | fails (UNDEFINED) |
| everything | PASS | fails (UNDEFINED) |

So every image that contains a cloned calibration block defeats `me7sum`'s discovery — with or without
by cloning the block — and every one of them seals and verifies through the record map. **`me7sum` can no longer be used as
the reference verifier for these images; `ME7Check` remains the gate.**

## 5. What this means for the ECU (and for risk #1 in PLAN.md §6)

The fact that the checksum apparatus travels with the calibration block is not only a tooling problem — it
tells us how the ECU itself verifies:

* **The app's CRC32 path builds absolute far pointers.** The discovery patterns `me7sum` needs for these
  checksums require `mov r8,#lo` / `mov r9,#seg` with segment `0x80–0x8F`
  (`csum__vag-csum.c:160-173`, `226-240`), i.e. the CRC is computed over an **absolute** `0x8…` range, not
  through a DPP register. The three CRC ranges are `0x810002–0x813FFE`, `0x814252–0x817F4E`,
  `0x818192–0x81FBB0`, and their stored values sit at `0x873C78/7E/84` — also outside the block.
  **Therefore the calibration CRC check always verifies bank 1 (stock) against stock values, whatever bank
  is selected**, and bank switching does not break it. `[inferred from the verifier's own code patterns]`
* **The boot-level main program word sum covers both banks.** Its range is `0x820000–0x8FFFFF`, which
  contains `0x888000–0x8A7FFF`, and its pair sits at `0x8FFFE0`. Both are re-stamped by the sealer — this is
  exactly why an unsealed image "does not start".
* **Residual question.** If some part of the app walked the calibration *through the shifted DPP* and
  compared against a stored CRC (absolute), a selected bank would fail that check even though the same tune
  flashes fine on its own. The evidence above argues against it, but only bench time settles it. A cheap
  belt-and-braces option exists: copy the canonical (bank-1) checksum-descriptor window into each clone, so
  that whichever way the table is read it returns the values that describe this image. It is not implemented
  because it changes what "a bank" is (no longer the tune's block verbatim) and should be an explicit
  decision, not a silent default.

## 6. Pipeline changes

| file | change |
|---|---|
| `tools/scripts/mm_seal.py` | **new** — record map + deterministic sealer; `--self-test`, `--map-out` |
| `tools/scripts/mm_build.py` | seals before writing (`--seal-map`, default `out/checksums.json`, `--no-seal` for raw builds) |
| `tools/scripts/mm_verify.py` | mode-aware audit; step **5**: all 74 records verify; step **6** whitelist now derived from the checksum map instead of a hand-written list |
| `out/checksums.json` | **new** — the authoritative 74-record map, tied to master MD5 `2a4202b8…` |
| `out/report_master.txt` | **new** — raw `me7sum -r` output the map is parsed from |
| `analysis/seal_matrix.txt` | **new** — the matrix above |
| `work_isolate.py` | rewritten as the reproducible sealing matrix |

`mm_verify.py` now also checks the banks, the redirect sites, the checksum-pointer safety and the diff
whitelist, so a single command is the release gate:

```powershell
python tools\scripts\mm_seal.py --map out\checksums.json --self-test --master <master>
python tools\scripts\mm_build.py --master <master> --bank2 <tune2> --bank3 <tune3> --delta 0x1E --out out\mm_bank2.bin
python tools\scripts\mm_verify.py <master> out\mm_bank2.bin 0x1E
C:\REA\me71\tools\me7sum\ME7Check.exe out\mm_bank2.bin
```

## 7. Artefacts

| file | content |
|---|---|
| `out/mm_delta0.bin` | redirects installed with delta 0 — must behave exactly like stock on the bench |
| `out/mm_bank2.bin` | delta `+0x1E`, whole calibration read from the vendor Stage1 block |
| `out/mm_bank3.bin` | delta `+0x22`, whole calibration read from the car-read Stage1 block |
| `out/checksums.json` | the 74-record checksum map of this software |
| `out/report_master.txt` | `me7sum -r` dump it was derived from |
| `analysis/seal_matrix.txt` | sealing matrix over banks / redirect variants |

The next hardware step is unchanged: bench-flash `mm_delta0.bin` first (it should be indistinguishable from
stock), then `mm_bank2.bin`, watching that boost target, lambda and ignition follow the selected bank.
