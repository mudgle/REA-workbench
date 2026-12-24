# Multimap sanity run — whole dump corpus

Date: 2026-12-08. Corpus: every `*.original` under `dump/`, **excluding `dump/bmw`**.

Reproduce: `node tools/sanity_multimap.js` (writes the CSVs below).

## Result

| outcome | files |
|---|---|
| **all installs + checks pass** | **217** |
| not EDC15P / wrong size (skipped) | 80 |
| EDC15P 512 KB but no multimap hook | 18 |
| failures | **0** |

Every one of the 217 hooked files passed all applicable profiles:

```
ghost:ok   clutchset:ok   clutch:ok
```

## What each file was put through

1. `derive` + `analyze` on the untouched buffer.
2. **ghost install** (`profile: ghost`) — stub written, hook patched, checksums re-sealed,
   `analyze` reports `profile=ghost`, stub offset matches the install result.
3. **clutchset install** (`profile: clutchset`) — same assertions.
4. **full install** (`profile: clutch`) when the EEPROM routine exists — same assertions,
   plus the VIN gate must read `removed` (the full stub is built VIN-free by design).
5. **reinstall with `replace: true`** over the already-installed image.
6. **clone codeblock 3 → 1** and re-seal.
7. Checksums checked with `verifyAuto` (DEV013/KESS layout), not the legacy table —
   this was the one test bug found: checking the legacy layout after a DEV013 reseal
   reported 6 stale blocks on otherwise good images.

No product code had to be changed: the failures in the first run were the harness
checking the wrong checksum layout and expecting a VIN gate that `install()` removes
by design.

## The 18 files without a hook

All early EDC15 variants with a different code signature (no `08 04 F0 94 …` hook):

```
038906019A 038906019BJ 038906019Q 038906019AM 038906019H
038906016T 038906016AH 038906016AJ 038906016AL 038906018FT 028906021JD
```

Multimap is not available for them with the current signature; they are reported as
`no_hook`, never patched.

## The 80 skipped files

| reason | files |
|---|---|
| EDC16/17, 512 KB | 76 |
| EDC16/17, 2 MB | 1 |
| non-EDC15P 512 KB (4E0907401H, 074906018D, petrol 37390602P44) | 3 |

These are outside the EDC15P multimap scope.

## Artifacts

- `docs/parity/multimap_sanity.csv` — per-file result, profiles, detail
- `docs/parity/multimap_nohook.txt` — the 18 no-hook files
- `docs/parity/multimap_skipped.txt` — the 80 skipped files
- `tools/sanity_multimap.js` — the harness (re-runnable)

## Multimap only (no ghost first)

The three profiles in the table are installed on **separate fresh copies** of each
original, so "clutch" is exactly the plain multimap path - nothing is installed
before it.

Re-checked explicitly over the whole corpus:

| test | files | result |
|---|---|---|
| EDC15P 512 KB with hook | 217 | - |
| ...with an EEPROM write routine | **217 / 217** | full multimap possible |
| plain multimap install (`profile: clutch`, gauge on, EEPROM persist, VIN-free stub) | **217 / 217 pass** | analyze: `profile=clutch`, `gauge=true`, `vinGate=removed`, checksums 0 bad |
| multimap, then add ghost on top (`profile: duo`, replace) | **217 / 217 pass** | analyze: `profile=duo`, checksums 0 bad |

So ghost is not a prerequisite: every hooked image takes a plain multimap install,
and the combined stub can be added afterwards. There were no files where the full
multimap failed or where the EEPROM routine was missing.
