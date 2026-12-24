# CK 360763 — codeblock, bank and naming layout

All offsets are file offsets into the 512 KiB image; CPU address = file offset +
`0x80000`.

## Physical layout

| CK/VAGSuite codeblock | Firmware ID byte | VAGSuite variant | Window (file) | Body | DPP0 | Status |
|---|---|---|---|---|---|---|
| 2 | `0x71B62` = `0x02` | **manual** | `0x6C000–0x7BFFF` | `0x70000` | `0x3C` | active boot bank |
| 3 | `0x51B62` = `0x03` | **4x4** | `0x4C000–0x5BFFF` | `0x50000` | `0x34` | alternate bank |
| 1 | `0x61B62` erased | **automatic** (slot erased) | `0x5C000–0x6BFFF` | `0x60000` | `0x38` | erased (all `0xC3`) |

**VAGSuite/EDC Suite ID mapping: 1 = automatic, 2 = manual, 3 = 4x4.**
The ID value, not the slot position, is the variant. See
[`../../../docs/CODEBLOCK_TYPES.md`](../../../docs/CODEBLOCK_TYPES.md).

A CK codeblock is a 0x10000 window: 0x4000 map/parameter half followed by a
0xC000 body. The suite `mm_core.js` calls only the body offsets "codeblocks" and
the 0x4000 prefixes "tails"; both descriptions refer to the same physical bytes.

The separate file range `0x7C000–0x7FFFF` (CPU `0xFC000–0xFFFFF`) is **not** one
of those tails or a map bank. It is a boot-block code/data region:

- file `0x7C000–0x7D1AF` (CPU `0xFC000–0xFD1AF`) is code. Ghidra contains 12
  functions/entries there (entry `flash_boot_block_entry` at `0xFC000` and
  additional seeded/auto-discovered functions).
- file `0x7D1B0–0x7FFFF` is largely `0xC3`/`0xFF` filler with sparse boot
  metadata/data, including `BOOT`/`V4.1`/`1234567890` around file
  `0x7FF00–0x7FFEF`.
- Its exact role is unresolved. It is outside the application/map checksum
  blocks and has no entry in the CK map catalogue.

The two populated banks are **near-identical**:

- `0x4C000–0x4FFFF` is byte-identical to `0x6C000–0x6FFFF`.
- The `0x50000` and `0x70000` bodies differ in only 14 bytes (codeblock IDs, a
  few code/data bytes and stored checksums).
- The map/calibration content is near-identical; the **codeblock ID byte is the
  variant discriminator**. No separate drivetrain coding byte was located.

## Firmware codeblock numbers versus catalogue labels

The firmware's own codeblock number is stored at body offset `0x1B62`:

| Bank | File address | Byte |
|---|---:|---:|
| CK codeblock 3 | `0x51B62` | `0x03` |
| CK codeblock 1 | `0x61B62` | `0xC3` (erased) |
| CK codeblock 2 | `0x71B62` | `0x02` (active) |

The codeblock numbers 2/3 are firmware-verified. The ID value maps to the
VAGSuite variant: **1 automatic, 2 manual, 3 4x4**. `4x4` also has support in
the CK 4x4 boost-map titles. The switch values are identical in both banks and
do not encode the variant.

## Naming conflicts

| Physical bank | Firmware/VAGSuite ID | Tool label (file ID) | Old reference map pack label (not authoritative) |
|---|---|---|---|
| `0x4C000–0x5BFFF` | codeblock 3, ID `03` | **CB3 4x4** | codeblock 2, manual |
| `0x5C000–0x6BFFF` | codeblock 1, ID erased | empty | codeblock 3, 4x4 |
| `0x6C000–0x7BFFF` | codeblock 2, ID `02` | **CB2 manual** | codeblock 1 (stock) |

EDC Suite's parser and map list follow the ID bytes: codeblock 3 is labeled
`[codeblock 3, 4x4]`, codeblock 2 is `[codeblock 2, manual]`. Some older
reference map packs used a shifted/reversed naming convention; those must not be
used to relabel the CK banks. The internal `CODEBLOCKS[].name` handles in
`mm_core.js` are DPP-slot names, not VAGSuite codeblock IDs; the UI now reads the
file ID byte.

## Boot-bank selection

- At CPU `0x910E0` the boot sets DPP0=`0x3C`, DPP1=`0x3D`; the executed path uses
  file `0x70000` (CK codeblock 2).
- The boot routine `0x92A26` enumerates and validates the three candidate DPP
  windows `0x34/0x38/0x3C` against the `0x67F9` header magic. The final bank
  selection criteria are not fully decoded; the active execution path is
  codeblock 2.
- DPP contexts used in Ghidra: boot entry `0/1/0x24`, flash-CRC area
  `0x3C/0x3D/0x24`, then `0x3C/0x3D/0x3E`; app main `0/0/2/3`, task code
  `0x3C/0x3D/0x3E` (DPP3=3). See `../ghidra/README.md`.

## Related structures in the active banks

| Structure | Codeblock 2 / manual (`0x6C000–0x7BFFF`) | Codeblock 3 / 4x4 (`0x4C000–0x5BFFF`) | Notes |
|---|---|---|---|
| 83-task table | file `0x704A4` (CPU `0xF04A4`) | file `0x504A4` (CPU `0xD04A4`) | 83 × 12 bytes; the 0x60000 copy is erased; both active copies are bit-identical |
| Task schedule | file `0x70288–0x704A3` | not separately verified (active copy at `0x70288–0x704A3`) | 16-bit `(period, task-record-offset, flags)` triples; F81A entries at `0x70408–0x70449` |
| Diagnostic/message table | file `0x72740` (CPU `0xF2740`) | file `0x52740` (CPU `0xD2740`) | `0x23xx`/`0x0Fxx` table; no verified consumer path found |
| Timing/config block (previously misidentified as flash immobiliser record) | file `0x72FBC` (CPU `0xF2FBC`) | file `0x52FBC` (CPU `0xD2FBC`) | pointer `0xF138A`→`0x2FBC`; +8 is the old `0x72FC4`/`0x52FC4` address; no immo-state semantics |

The "flash-side immobiliser records" at `0x72FC4`/`0x52FC4` are fields inside the
timing/config block, not immobiliser state. The real immobiliser state is the
external EEPROM byte 0x1B0 and the authentication check is in task62/63; see
`immobiliser.md` and `../security/security_login.md`.

## Checksum and verify code

- Flash checksum gate: CPU `0x914D0` (file `0x114D0`), rolling hash seed
  `0xEFCD8631`.
- CPU `0x91550` (file `0x11550`): an **EEPROM signature check** comparing EEPROM
  byte 0x4F with `0xD1`, not the flash checksum.
- App block signature/hash: CPU `0x918FC`/`0x91960`; "TSW V" strings at file
  `0x8000`/`0xFFE0`; separate from the VAGSuite image checksum blocks.
- VAGSuite 11-end layout matches the stored values at the five primary ends
  `0x14000`, `0x4C000`, `0x50000`, `0x50B80`, `0x5C000`; `0x60000`/`0x60B80`/
  `0x6C000` are erased, `0x70000`/`0x70B80` contain copies of the
  `0x50000`/`0x50B80` values, and `0x7C000` does not match the simple cumulative
  hash. See `checksums.md` and `../research/codeblocks_codings.md`.

## Map access

Most map data is accessed indirectly: engine tasks call the mask-ROM map helper
with pointer-slot IDs, and the Ghidra flash program leaves the mask-ROM targets
external. After manually verifying base-register pointer chains, **seven direct
references to three active-bank maps** remain:

- MAP/MAF switch: `task24_init`/`task24_main` (4 byte reads);
- Left Foot Brake switch: `task47_main`;
- SVBL Boost limiter: `task56_main`.

Raw Ghidra register-indirect references can be false positives when the base is
in the DPP3/RAM window (`0xC000–0xFFFF`); only the manually verified references
are retained. See `../maps/maps_ghidra_xrefs.csv`,
`../maps/maps_all.json` and `../research/tasks_os.md`.

See also:

- `../maps/README.md`, `../maps/FIELDS.md`, `../maps/map_index.md`
- `../ghidra/README.md`
- `../security/security_login.md`
- `../research/tasks_os.md`, `../research/codeblocks_codings.md`
