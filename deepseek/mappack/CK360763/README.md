# CK 360763 — EDC15P super mappack

Complete working pack for the **CK 360763** EDC15P 512 KiB flash image:
Ghidra project and full exports, all recovered maps (raw data, axes and scales),
codeblock/bank codings, diagnostics/sensor maps, task/OS research, security/login
analysis and the external-EEPROM findings.

## Target

| Field | Value |
|---|---|
| Image | `sources/ck360763.bin` |
| Size | 524,288 bytes (512 KiB) |
| SHA-256 | `DD9ECB871DB324D4248240CACC3401EC3EDEA172B7A0CAF4EA9467B02CF72D24` |
| ECU | Bosch 0281010308 / VAG 038906019CK |
| Software | 1037360763 (CK 360763) |
| CPU address mapping | CPU = file offset + `0x80000`; flash block `0x80000–0xFFFFF` |

The "whole EDC15P binary" scope of this pack is this CK 360763 image, the image
used throughout the CK analysis. Other EDC15P variants in the workspace (CC, CJ,
DF, etc.) are separate targets and are not included here.

## Start here

| Path | What it is |
|---|---|
| `maps/README.md` | Map methods, counts, bank layout and caveats. |
| `maps/FIELDS.md` | JSON/CSV field guide and scaling formula. |
| `maps/map_index.md` | All active maps by bank/category. |
| `maps/maps_all.json` | Full active pack: 500 maps with raw 16-bit cells, axes, scale metadata and complete reference records. |
| `maps/maps_all.csv` | One-row summary of the same maps. |
| `maps/maps_ghidra_xrefs.csv` | The seven manually verified direct map references. |
| `ghidra/README.md` | Ghidra project, seeding, DPP contexts, boot-block analysis, exports and limitations. |
| `ghidra/exports/disassembly.txt` | Full 73,015-instruction Ghidra disassembly with function headers. |
| `ghidra/project/CK_FULL.gpr` | Copy of the final analyzed Ghidra project. |
| `codings/README.md` | Index of bank/coding, diagnostics/sensor, immobiliser and checksum findings. |
| `codings/bank_layout.md` | Codeblock/DPP layout, firmware IDs, boot-block region and the CK-vs-suite codeblock naming conflict. |
| `codings/variant_codings.md` | Codeblock labels, switch values, manual/4x4 caveats and the external EEPROM layout. |
| `codings/immobiliser.md` | Correction: the supposed flash immobiliser record is a timing block; the real immobiliser state is in the external EEPROM. |
| `codings/diagnostics_sensors.md` | Diagnostic table, KAN/ADC, Bosch RAM scales, task roles and the absent-rail-actual result. |
| `codings/checksums.md` | CK-specific checksum results, EEPROM signature check, app/boot hashes. |
| `eeprom/README.md` | Dedicated external-EEPROM map: 512-byte field/byte map, copies, checks, boot/validation/default-init paths and unknowns. |
| `eeprom/eeprom_editor.html` | Standalone browser EEPROM editor for CK 360763 and Bosch ME7.5 95040: display fields/hex, edit identity/immo, recalculate checksums, immo off/on, save a 512-byte dump. |
| `security/security_login.md` | Full security/login/immobiliser/EEPROM report. |
| `security/README.md` | Security evidence index and summary. |
| `research/tasks_os.md` | Task table, task roles, schedule groups and diagnostic-table access path. |
| `research/README.md` | Research report/artifact index. |
| `research/codeblocks_codings.md` | Codeblock headers, boot selection, checksums, variant and diagnostics research. |
| `docs/README.md` | Prior CK extraction report and source documents. |
| `docs/CK360763_VERIFIED_EXTRACTION.md` | Prior detailed CK extraction report (some claims are corrected below). |
| `sources/README.md` | Source image identity. |

## Quick facts

### Ghidra

- Project: `CK_FULL.gpr`, program `ck360763.bin`, language `C166:LE:16:default`,
  compiler `tasking`, flash at `0x80000`.
- 499 functions, 73,015 instructions, 51,770 code references, 3,891 defined data
  items and 15,415 all-symbol enumeration entries (GhidraInfo base symbols 1,318).
- Application code is largely `0x80000–0xC6xxx`; the map/parameter banks are
  `0xCC000–0xFBFFF`. The separate boot-block code area at CPU
  `0xFC000–0xFD1AF` (file `0x7C000–0x7D1AF`) was seeded and disassembled; it has
  12 Ghidra functions/entries. The remainder is filler/data and boot metadata
  (`BOOT`, `V4.1`, `1234567890`) around file `0x7EBFA–0x7FFEF`. Its exact role
  remains unresolved.
- The flash calls mask-ROM services (map helper, OS) that are outside this
  512 KiB project. The simulator mask ROM `irom_boot5.bin` is patched and is not
  original ECU firmware.
- Meaningful ASCII strings include the version signature
  `TSW V2.10 071298 3115 CC556/ESB` at file `0x8000`/`0xFFE0`, the ECU ID
  `038906019CK 1,9l R4 EDC SG 1343 28SA5000 0281010308 FD6DC400 038906019CK 11/00`
  at file `0x5336A`/`0x7336A`, and placeholder VIN templates such as
  `V4.11234567890…` at `0x13FC4`/`0x5BFCA`/`0x7BFCA`. No real VIN, SKC, login or
  immobiliser string is present.

### Codeblocks and banks

| CK codeblock | Firmware ID byte | RefSuite variant | Window | Active status | DPP0 at boot |
|---|---|---|---|---|---|
| 2 | file `0x71B62` = `0x02` | **manual** | `0x6C000–0x7BFFF` | active boot bank | `0x3C` |
| 3 | file `0x51B62` = `0x03` | **4x4** | `0x4C000–0x5BFFF` | alternate bank | `0x34` |
| 1 | file `0x61B62` erased | **automatic** (slot erased) | `0x5C000–0x6BFFF` | erased | `0x38` |

- Codeblock numbers 2 and 3 are **firmware-verified** by the ID bytes. The
  RefSuite/EDC Suite ID mapping is **1 = automatic, 2 = manual, 3 = 4x4**;
  see [`../../docs/CODEBLOCK_TYPES.md`](../../docs/CODEBLOCK_TYPES.md).
- The two populated banks are **near-identical**: the `0x4C000–0x4FFFF` and
  `0x6C000–0x6FFFF` halves are byte-identical, and the `0x50000`/`0x70000` bodies
  differ in only 14 bytes (codeblock IDs, a few code/data bytes and checksums).
  The ID byte is the variant discriminator; no separate drivetrain coding byte
  was located. The MAP/MAF and Left Foot Brake switch values are identical in
  both banks.
- The boot code enumerates all three candidate banks against magic `0x67F9`, but
  the executed path fixes DPP0=`0x3C` (codeblock 2); the final selection criteria
  are not fully decoded.
- EDC Suite's parser/map list follows the ID bytes: `[codeblock 3, 4x4]` at
  `0x4C000` and `[codeblock 2, manual]` at `0x6C000`. Internal `mm_core.js`
  `CODEBLOCKS[].name` values are DPP-slot handles, not RefSuite IDs; the web tool
  now reads the file ID byte for its labels. Older reference-map naming used a
  shifted/reversed convention. See `codings/bank_layout.md`.

### Maps

- **500 active maps** (250 per populated bank): **138 CK/RefSuite detected** and
  **362 reference-extended** maps.
- The maps include the full ExternalMapEditor map layout for the two CK banks. The reference
  pack's 252 maps for the erased codeblock 1 bank are listed separately in
  `maps/maps_reference_erased_bank.json`.
- CK scale confidence: 120 high, 2 medium (the two MAP/MAF switch maps), 16 low
  (same role, reference dimensions/address differ). All 138 CK-detected maps
  validate structurally.
- Two reference `[flashbank]` maps were not valid at their CK addresses; 12
  reference active-bank entries were rejected as version/erasure conflicts.
- No direct Ghidra references to map data were found for most maps; the engine
  uses the mask-ROM map helper and pointer-slot IDs. Three maps have **seven**
  manually verified direct references: MAP/MAF switch (`task24_init`/`task24_main`),
  Left Foot Brake switch (`task47_main`), and SVBL Boost limiter
  (`task56_main`). Raw Ghidra references can contain DPP false positives; only
  the verified set is retained.
- Both populated banks have near-identical map data, so the pack contains the
  same map layout twice; this is intentional for completeness of both windows.

### Tasks / OS

- Task table: file `0x704A4` / `0x504A4`, 83 × 12 bytes, **bit-identical in both
  populated banks**; the `0x60000` copy is erased.
- Verified record fields: +0 stack limit (STKOV), +2 R0, +4 main entry, +6 CP/tag,
  +8 init entry, +10 segment; entry = `(seg<<16)|offset`.
- 81/83 mains and 83/83 inits are valid code. Exceptions: task19_main is an
  alternate entry inside task15_main; task60_main points into erased flash (init
  is valid).
- Eleven F81A engine tasks: 5, 7, 18, 30, 31 (LDR), 32, 33, 34, 35, 58, 64.
  **Correction:** the F81A tasks are present in the schedule at
  `0x70408–0x70449`; the earlier 19-entry group simply does not contain them.
- Roles verified: CAN tasks 69, 70, 71 (+38/62 via CAN helper); USART/KWP serial
  task 59; ADC task 6; task64 also accesses S0TBUF/S0RBUF; task24 reads the
  MAP/MAF switch; task47 reads the Left Foot Brake switch; task56 reads the SVBL
  Boost limiter.
- Diagnostic table at file `0x72740`/`0x52740` exists, but **no direct,
  pointer-slot or mask-ROM access path was found**. The 445 Ghidra references
  inside the table range are register-indirect DPP artifacts. The consumer is
  unresolved. No DTC table was found in the flash; DTCs are expected in the
  external EEPROM. See `research/tasks_os.md`.

### Codings, EEPROM, security and "logins"

- CK variant switch values: MAP/MAF = `0` (MAF) in both active banks; Left Foot
  Brake = `1` (ON) in both banks. They do not encode manual/4x4.
- The flash boots by reading a 512-byte image from an **external serial EEPROM**
  into RAM `0xC800–0xC9FF` (boot `0x91440` → `FUN_092a26`; read via `FUN_0902f2`,
  byte write via `FUN_0902be`, a bit-banged P2.8/P2.9 interface).
- EEPROM fields (hex, with RefSuite decimal equivalents): signature byte 0x4F
  (`0xD1` expected); key/coding 0x131 (14 bytes, copy 0x163; 305/355); VIN 0x140
  (17 bytes, copy 0x172; 320/370); coding word 0x160 (352); immobiliser byte
  0x1B0 (copy 0x1DE; 432/478); mileage 0x1BF–0x1C2 (447–450). The dedicated
  [EEPROM map](C:/REA/deepseek/mappack/CK360763/eeprom/README.md) documents all
  mapped fields, check bytes/copies, the full 512-byte byte map, and the
  boot/default-init/repair access paths. A
  [browser editor](C:/REA/deepseek/mappack/CK360763/eeprom/eeprom_editor.html)
  can load/edit/save a 512-byte dump and recalculates the known check bytes.
  The same editor has a **Bosch ME7.5 95040** mode: auto-detects the split
  VIN/Immo-ID layout, displays SKC, cluster code, soft coding, tuner tag, P0601
  DTC and flash counters, toggles the immobiliser flags at 0x12/0x22, and
  recalculates the 16-byte-row 95040 checksums and backup rows.
- The flash reads VIN/key/coding and can repair a bad copy via `FUN_0935e8`.
  It does not contain a real VIN. The RefSuite coding word at 0x160 has no direct
  stock reference; its indirect/runtime use is unresolved.
- **Real immobiliser state** is the EEPROM byte at 0x1B0 → RAM
  `0xCA14→0xC394→0xC2FC`. Observed values: `0x60` off, `0x73` on/accepted,
  `0x33`, `0x53` invalid. `task00_init` checks the key/VIN copies when the state is
  0x73/0x33.
- The actual immobiliser authentication is a fixed 16-bit check in task62/63
  (around CPU `0xA561E`): `expected = ~((code | 0xA542) ^ 0x4281)`, where the code
  comes from EEPROM 0x1AA (or the redundant 0x3E/0x42/0x52 triple) and 0x4281 is
  the word at CPU `0xF33E8`; on a match the status is set to 0x73 (or 0xF3 if a
  variant bit is set). It is not KWP service 0x27 and has no seed/key exchange.
- **Correction:** the bytes at file `0x52FC4`/`0x72FC4` (suite signature
  `70 17 70 17 30 75 08 00 2C`) are **not** an immobiliser state record. They are
  fields at +8 of a 16-bit timing/config block whose real base is file
  `0x52FBC`/`0x72FBC`; the byte at record+9 is the high byte of the 16-bit timeout
  `0x012C`. It is read only as timing values, has no writers, and is not compared
  with 0x01/0xFF. The suite's flash-side immobiliser heuristic targets this block
  and is not a real immobiliser switch for CK.
- **No KWP service 0x27 handler, seed/key algorithm, 4-digit SKC or login string
  exists in the 512 KiB flash.** The app service dispatcher `FUN_08a874` has a
  zero descriptor for 0x27; populated entries cover 0x10, 0x11, 0x12, 0x1C and
  0x20. RefSuite's "Login key"/4-digit immobiliser login/SKC is a tool-side item
  associated with the external EEPROM; the actual EEPROM data or a verified
  tool-side derivation is required. See `security/security_login.md`.
- Flash checksum gate at CPU `0x914D0` uses the rolling hash seed `0xEFCD8631`.
  CPU `0x91550` is **not** the flash checksum; it compares EEPROM byte 0x4F with
  `0xD1`. The app block has a separate signature/hash check at `0x918FC`/`0x91960`
  (`TSW V` strings). The RefSuite 11-end checksum table matches the five primary
  ends; the 0x60000 family is erased, 0x70000/0x70B80 contain copies of the
  0x50000/0x50B80 values, and 0x7C000 does not match the simple cumulative hash.
  See `codings/checksums.md` and `research/codeblocks_codings.md`.
- Diagnostic measurements, KAN/ADC slot mapping, Bosch RAM scales and the absent
  common-rail pressure actual are documented in `codings/diagnostics_sensors.md`
  and `docs/CK360763_VERIFIED_EXTRACTION.md`.

## Corrections to earlier CK assumptions

The following earlier findings were either incomplete or wrong; the final
position is in the linked reports above:

1. **F81A schedule:** F81A entries are present later in the task schedule
   (`0x70408–0x70449`); the 19-entry group at `0x70288` alone does not contain
   them.
2. **Flash-side immobiliser records:** `0x52FC4`/`0x72FC4` are not immobiliser
   state; the real state is the external EEPROM byte 0x1B0. The suite's
   `immoHits`/`immoSet` heuristic is not valid for CK.
3. **CK_VERIFY_SIG at 0x11550:** it is an EEPROM signature check (`0x4F == 0xD1`),
   not the flash checksum gate at 0x914D0.
4. **manual/4x4 labels:** codeblock IDs 2/3 are firmware-verified; the ID value
   maps to variant **1 automatic, 2 manual, 3 4x4**. CK has ID3 (4x4) at
   `0x4C000`, ID2 (manual) at `0x6C000`, and the ID1 automatic slot erased. The
   banks are near-identical; the codeblock ID is the variant discriminator and no
   separate drivetrain coding byte was found.
5. **Map xrefs:** raw Ghidra references contain DPP/RAM false positives; only
   three maps have verified direct references (seven refs).
6. **Strings:** the image also contains the ECU ID and placeholder VIN templates;
   it does not contain a real VIN or login/SKC string.
7. **Task mains:** task60_main points into erased flash; task19_main is an
   alternate entry inside task15_main; 81/83 mains are seeded.
8. **0x7C000 region:** it is not a map tail; it contains boot-block code and
   boot metadata/filler.
9. **EEPROM boot check byte for word 0x050:** it is `0x05C`, not `0x05E`
   (`0x05E` belongs to the word at 0x046). The full set of boot check bytes is
   listed in `eeprom/README.md`; the browser editor uses the boot-code offsets.

## Verified versus unresolved

**Verified in this pack**

- 138 CK RefSuite map definitions validated structurally; 488 valid active
  reference groups; 500 active maps merged; 252 reference maps for the erased bank
  and 2 global unverified maps separated.
- Codeblock layout, firmware ID bytes, boot-bank execution path, task table and
  schedule groups, task roles, flash checksum gate, app/boot checksum behavior.
- Flash-side and external EEPROM security logic; absence of KWP 0x27/login/SKC in
  the flash; actual EEPROM immobiliser state path; external-EEPROM field/copy/
  check/byte-map layout and access paths.
- Full Ghidra export and boot-block code analysis.

**Unresolved / needs external data**

- External EEPROM contents (real VIN, key/coding, immo code/state, mileage,
  signature 0x4F) and the physical EEPROM part/protocol.
- Original mask ROM (only a simulator-patched ROM is available); semantics of ROM
  routines `0x1584`, `0x2A1E`, `0x2D12`.
- Diagnostic-table consumer; whether task59/task64 or a mask-ROM service reads
  it.
- Complete task-role classification (many tasks remain unclassified); exact
  schedule period/flag semantics.
- True manual/4x4 association and the erased codeblock 1 contents; no drivetrain
  coding byte found.
- Boot-block role; details of the 0x9152E guard and the 0x7C000 checksum/trailer
  rule.
- Map-to-task usage through the mask-ROM map helper; the 16 low-confidence map
  scales; identity/confidence of reference-extended maps not in CK RefSuite.
- Whether a real EEPROM RefSuite "Login key" can be derived; the tool's internal
  computation was not run.

## Ghidra reproduction

The project was imported with `BinaryLoader` at base `0x80000` and
`C166:LE:16:default` / `tasking`, then seeded and fully analyzed. Scripts and
commands are in `ghidra/scripts/` and `ghidra/README.md`. The exported listing is
`ghidra/exports/disassembly.txt`; machine-readable function/reference exports are
alongside it.

## Safety and scope

- The image is treated as read-only for analysis; all generated files are under
  this mappack.
- No RefSuite execution or debugger attachment was performed for this pack.
- The pack does not claim values not present in the image: unknown/absent items
  are recorded as unresolved, and external EEPROM/login data is explicitly
  separated from flash findings.
