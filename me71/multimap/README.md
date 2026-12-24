# ME7.1 multimap — project folder

3 selectable tunes on a Bosch ME7.1 (`4B0907551G`, Audi A6 2.7T tiptronic), switched from the **cruise main
switch**, implemented by cloning the 64 KiB calibration bank and shifting page pointers.

**Read [`PLAN.md`](PLAN.md) first** — it is the decision document (architecture, work packages, acceptance
criteria, risks, open questions).

## Layout

| path | content |
|---|---|
| `PLAN.md` | the consolidated plan — prior art + definitions + measurements → design + work packages |
| `FLASH.md` | **which image to flash on the bench/car, in what order, and how to recover** |
| `log/` | **me7logger session for the cruise-switch test** — `README.md`, `cruise_switch.cfg`, `summarize.py` |
| `HOOKS.md` | **how the calibration reads are redirected** — census, register conventions, 579 page constants |
| `SEALING.md` | **why `me7sum` cannot seal these images, and the deterministic sealer that does** |
| `STATUS.md` | build status, the three verified images, next steps |
| `BANKS.md` / `banks.json` | **the three tunes and which bank each one goes to** (readable / machine-readable) |
| `BACKGROUND.md` | the detailed evidence narrative behind the plan (two addressing paths, prior-art table, signal list) |
| `analysis/` | every scan used, with its output (`*.py` / `*.txt`) — reproducible, no dependencies beyond Python 3 |
| `defs/` | map definitions: `8D0907551L.json` / `.xdf` generated locally with `me7info` v0.1.1 (the verified automatic reference box) |
| `ghidra/` | `ME7Survey.java` — Ghidra C166 headless survey script used to import the image |
| `bins/` | `MANIFEST.md` — which binary may become which bank, and which must never be used |
| `tools/` | `README.md` — where the checksum tooling lives and how to run it |

## Reproduce the measurements

```powershell
python analysis\dppscan.py     # DPP census, free space, bank alignment
python analysis\ptrscan2.py    # 743 R12/R13 pairs, 484 in the cal bank, 27 helper routines
python analysis\bankscan.py    # DPP prologue blocks, EXTP census
python analysis\hooks.py       # all 42 near-path hook sites with context bytes
python analysis\family.py      # same structure across 4B0G / 4B0T / 8D0L

# WP1 tools - derive the addressing map for any ME7.1 image
python tools\scripts\mm_locate.py ..\definition\4B0907551G-350241-original.bin
python tools\scripts\mm_audit_far.py            # far-path census -> analysis/far_census.txt
python tools\scripts\mm_locate.py test.bin --expect analysis\hookmap_4B0907551G.json      # audit a build
```

Outputs are checked in next to the scripts, so the numbers in `PLAN.md` can be re-derived without re-running
anything.

## Status

| item | state |
|---|---|
| feasibility | **done** — yes, with public precedent on the same engine family |
| addressing model | **done** — measured, and confirmed family-wide across three images |
| bank layout | **done** — `0x888000` / `0x898000`, deltas `+0x1E` / `+0x22` |
| **bank assignment** | **done** — bank 1 original (base), bank 2 vendor Stage1, bank 3 car-read Stage1 (`banks.json`) |
| hook census | **done** — 37+5 near page loads, 479+58 far page loads; 24 far helpers in two register conventions |
| locator / auditor (WP1) | **done** — `mm_locate.py` + `mm_audit_far.py`; census in `analysis/far_census.txt` |
| redirect mechanism | **done** — 579 in-place page-constant rewrites, no inserted code (`HOOKS.md`) |
| installer / patcher | **done** — `tools/scripts/mm_build.py` (+ `mm_seal.py`), modes `lit` (default) and `stub` |
| sealing | **done** — `tools/scripts/mm_seal.py`; 74/74 records reproduce on the master, ME7Check clean |
| built images (WP2/WP3) | **done** — `out/mm_delta0.bin`, `out/mm_bank2.bin` (`+0x1E`), `out/mm_bank3.bin` (`+0x22`) |
| bench / car validation | **next** — bench `mm_delta0.bin` first, then `mm_bank2.bin` |

## Not in this folder

* `..\..\Ghidra` project: `C:\REA\me71\ghproj` (imported image), user settings redirected to `C:\REA\me71\ghhome`.
* Checksum tooling: `C:\REA\me71\tools\me7sum` (see `tools/README.md`).
* Original 1 MiB binaries (too large to duplicate; see `bins/MANIFEST.md` for paths and hashes).
