# Compatibility and verification matrix

Addresses are CPU addresses (file offset = CPU − 0x80000).
"hook" = where the 4-byte `CALLS` is written; "EE" = EEPROM byte-write routine
patched into the stub at stub+0x38.

| image | part / SW | family | hook | EE_WRITE | codeblocks | install | verify |
|---|---|---|---|---|---|---|---|
| `fixed multimap … .BIN` (donor) | 038906019KC / 1037366500 | Edc15pV41 | 0x94784 | 0x9036A | 3 populated | already installed, VIN-locked | `strip-vin` → VIN-free (unsealed donor) |
| `test_019DF_1037360018.bin` | 038906019DF / 1037360018 | Edc15pV41 | 0x9461E | 0x902BE | 3 populated | **OK** | **FLASH-READY** |
| `test_019CJ_1037354461.bin` | 038906019CJ / 1037354461 | Edc15pV41V2 | 0xA8298 | 0x90CFC | 2 populated + 1 sparse | **OK** | **FLASH-READY** (one stale stock block repaired) |
| `test_019CC_1037354372.bin` | 038906019CC / 1037354372 | Edc15pV41V2 | 0xA8298 | 0x90CFC | 2 populated + 1 sparse | **OK** | **FLASH-READY** |
| `work_multimap.bin` (019DF 1037360447) | 038906019DF / 1037360447 | Edc15pV41 | 0x9461E | 0x902BE | 3 populated | (same as 1037360018) | stock image, checksums OK |

Both multimap flavours are covered: **with** the clutch+CANCEL gauge toggle
(rpm / IAT / boost) and **without** it (tacho always rpm). Both persist to EEPROM
byte 0x20; the only difference is the 2-byte dispatch patch at stub 0x292.

## What "OK / FLASH-READY" means here

* hook signature found exactly once, stock bytes `08 04 F0 94` confirmed at it;
* stub written into erased flash, 256-byte aligned, does not overlap anything;
* `CALLS` encoding verified by disassembly (Ghidra C166:LE:16) at the new site;
* stub disassembles to the same instruction stream as the donor (relative
  branches unchanged), VIN gate removed, EE_WRITE retargeted;
* every output image re-seals to a valid checksum set in its own layout;
* a byte-level diff of input vs output only shows the stub, the hook, the cloned
  bank (if requested) and the checksum words.

## What is *not* verified here

Flash images cannot prove electrical behaviour. Before road use, on a bench:

1. the ECU boots and idles on the stock codeblock;
2. clutch + cruise SET steps map 1 → 2 → 3 → 1 and the tacho flashes
   4000 / 8000 / 12000 rpm;
3. clutch + cruise CANCEL cycles tacho: rpm → IAT → boost;
4. key off / key on returns to the last selected map (persistent variant);
5. no fault codes, no limp mode, EEPROM byte 0x20 read back equals the map.

If a car uses different switch wiring, or the tool reports the input bytes are
not the expected ones, use `--no-persist` first to validate the map switch
without touching EEPROM.

## Codeblock cloning rules

* source `stock` (= DPP 0x3C, file 0x70000) is the bank the ECU boots on in every
  tested image — the car's own calibration;
* `--clone <src> --ensure N` fills *empty* (≥98 % erased) slots until N codeblocks
  are populated — this is how a single-dataset image reaches 2 or 3;
* `--clone <src> --to all --overwrite` unifies all three slots on one dataset —
  this is how a manual car stops carrying automatic/4x4 calibrations;
* the codeblock ID byte is a separate, reliable variant marker:
  **1 = automatic, 2 = manual, 3 = 4x4**. It can sit in different DPP slots on
  different software (DF, CK 360763, KC 6500), so read the ID instead of assuming
  the slot. Copying preserves a populated target's ID and gives an empty target
  the missing ID. See [`CODEBLOCK_TYPES.md`](CODEBLOCK_TYPES.md);
* CC/CJ have a *sparse* 0x60000 slot (checksummed calibration, not free), so they
  can be unified but not grown to three without destroying data;
* DF and the KC donor have three full banks and can be unified freely.

## Known per-image notes

* **KC donor** — the working multimap image has no valid upper-block checksums
  (bench image with checksum verification disabled). `strip-vin` therefore leaves
  it unsealed by design; `install` refuses it because there is no layout to
  re-seal. The 4-byte VIN gate patch and the zeroed compare block are the only
  differences to the donor.
* **CJ** — the stock image arrived with one stale checksum block; the tool adopts
  the canonical V2 layout and repairs it while installing.
* **CC/CJ** — 0x60000 is sparse, not empty: `--ensure 3` will not touch it.
* **EEPROM slot** — byte 0x20 is the reserved free byte on every EDC15 ECU, at the
  same place, so the persistent build needs no per-software probing. It writes
  exactly one byte there and mirrors it at RAM 0xC820.
* **RAM-only build** (`--no-persist`) — no EEPROM write at all; map reverts at
  key-off. Useful for a first bench check, not a workaround for the slot.
