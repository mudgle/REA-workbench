# CK 360763 — codeblock/variant labels, switches and external EEPROM

> **Codeblock ID mapping (RefSuite/EDC Suite):** ID **1 = automatic**,
> **2 = manual**, **3 = 4x4**. CK 360763 has ID3 (4x4) at `0x4C000`, ID2
> (manual) at `0x6C000`, and the ID1 (automatic) slot erased at `0x5C000`.
> The ID bytes are the variant identifiers; see
> [`../../../docs/CODEBLOCK_TYPES.md`](../../../docs/CODEBLOCK_TYPES.md).

## Codeblocks: firmware identity vs catalogue labels

| CK codeblock | Firmware ID byte | RefSuite variant | Physical window | Status |
|---|---|---|---|---|
| 2 | file `0x71B62` = `0x02` | **manual** | `0x6C000–0x7BFFF` (body `0x70000`, DPP0 `0x3C`) | active boot bank |
| 3 | file `0x51B62` = `0x03` | **4x4** | `0x4C000–0x5BFFF` (body `0x50000`, DPP0 `0x34`) | alternate bank |
| 1 | file `0x61B62` erased | **automatic** (slot erased) | `0x5C000–0x6BFFF` (body `0x60000`, DPP0 `0x38`) | erased |

- The codeblock numbers 2 and 3 are **firmware-verified** by the ID bytes.
- The same ID values map to the variant labels on DF and KC 6500:
  **1 automatic, 2 manual, 3 4x4**. The browser's Gearbox Type column can still
  report Manual for several blocks; the ID is the reliable variant discriminator.
- No separate drivetrain coding byte was found beyond the codeblock ID byte.
- The two populated banks are **near-identical**: `0x4C000–0x4FFFF` is
  byte-identical to `0x6C000–0x6FFFF`, and the `0x50000`/`0x70000` bodies differ
  in only 14 bytes (codeblock IDs, a few code/data bytes and checksums).
  The map/calibration content therefore does not distinguish manual from 4x4.
- The boot routine scans all three candidate banks against magic `0x67F9`; the
  executed path fixes DPP0=`0x3C` (codeblock 2). The exact selection criteria
  are not fully decoded.
- The internal `mm_core.js` `CODEBLOCKS[].name` values are DPP-slot handles, not
  RefSuite codeblock IDs. The tool now reads the file ID byte and labels the
  banks as CB3 (4x4) and CB2 (manual). Older ExternalMapEditor reference-map naming used a
  shifted/reversed convention; the ID bytes and EDC Suite map labels are
  authoritative. See `bank_layout.md`.

## Variant-specific switch maps

| Map | CK window | File offset | CPU address | Raw value | Stated meaning |
|---|---|---|---:|---:|---|
| MAP/MAF switch | codeblock 2 | `0x71B4A` | `0xF1B4A` | `0` | 0 = MAF, 257/0x101 = MAP |
| MAP/MAF switch | codeblock 3 | `0x51B4A` | `0xD1B4A` | `0` | 0 = MAF, 257/0x101 = MAP |
| Left Foot Brake Switch | codeblock 2 | `0x71D74` | `0xF1D74` | `1` | 1 = ON (default), 0 = OFF |
| Left Foot Brake Switch | codeblock 3 | `0x51D74` | `0xD1D74` | `1` | 1 = ON (default), 0 = OFF |

Both banks select **MAF** and **left-foot brake ON**. The values are identical in
both banks and do not encode a variant.

Verified direct reads: task24_init/task24_main read the MAP/MAF switch at
0x71B4A; task47_main reads the Left Foot Brake switch at 0x71D74; task56_main
reads the SVBL Boost limiter at 0x71B96. Raw Ghidra register-indirect references
can be DPP false positives; see `../maps/README.md`.

## External EEPROM fields (not inside the 512 KiB flash)

The flash boots by reading 512 bytes from an external serial EEPROM into RAM
`0xC800–0xC9FF` (boot `0x91440` → `FUN_092a26`; read `FUN_0902f2`; byte write
`FUN_0902be`). The EEPROM is a separate device; its contents are not in this
image.

| EEPROM field | Offset (hex / decimal) | Notes |
|---|---|---|
| signature byte | `0x04F` / 79 | expected `0xD1`; checked at CPU 0x91550 and 0x93540 |
| key / coding, 14 chars | `0x131` / 305 (copy `0x163` / 355) | RefSuite "Immo code (14 ch)" |
| VIN, 17 chars | `0x140` / 320 (copy `0x172` / 370) | no real VIN in flash |
| coding word | `0x160` / 352 | no direct stock flash reference found |
| immobiliser code | `0x1AA` / 426 | 16-bit code used in task62/63 authentication |
| immobiliser byte | `0x1B0` / 432 (copy `0x1DE` / 478) | `0x60` off / `0x73` on; actual state source |
| mileage | `0x1BF–0x1C2` / 447–450 | copied to RAM |
| redundant code copies | `0x03E`, `0x042`, `0x052` | majority-voted |

`task00_init` validates the key/VIN copies with XOR checks and can rewrite an
invalid copy through `FUN_0935e8` → `0x0902BE`. The actual immobiliser state and
authentication code are documented in `immobiliser.md`; the suite's "flash-side
immobiliser record" heuristic is a false positive on the timing block at
0x72FBC/0x52FBC.

## "Login key" / SKC

The full field/copy/check map is in `../eeprom/README.md`. RefSuite's EEPROM editor UI has a **Login key** / "4-digit immobiliser login/SKC
code (decimal)" field, but:

- the documented EEPROM layout contains no such field;
- the 512 KiB flash contains no login/SKC string, 4-digit code, seed/key routine
  or KWP service 0x27 handler;
- the app service table at CPU 0x8A814 has a zero entry for 0x27.

The Login key is therefore tool-side/external. Recovering it would require the
external EEPROM context and/or a verified RefSuite derivation; it cannot be
recovered from this flash image alone. See `../security/security_login.md`.
