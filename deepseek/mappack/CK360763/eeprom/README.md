# CK 360763 — external EEPROM map

This directory maps the **external 512-byte serial EEPROM** that the CK 360763 flash expects and reads at boot. The EEPROM is a separate device; its user data is **not** stored in the 512 KiB flash image. The map is derived from the firmware's EEPROM access/validation logic and code analysis; actual byte values require a dump of the external EEPROM.

## Editor

`eeprom_editor.html` is a standalone browser editor for the EEPROM dump. Open it directly in a browser; no server or network connection is used, and the file stays local.

- Load a 512-byte `.bin` dump and see the VIN, key/coding, coding word, immobiliser state/code, mileage, boot check fields, data blocks and the complete 512-byte hex dump.
- Edit VIN (17 chars), key/coding (14 chars), the coding word, the 3-byte field, immobiliser state/code and mileage. Identity edits update the duplicate and recalculate the check bytes when auto-recalc is on.
- **Delete immobiliser**: writes `0x60` to the state byte and its copy; an option also blanks key/coding to `0xFF`.
- **Check bytes**: the editor recalculates the XOR-checked identity fields and the boot word/byte checks; it also has a separate button to set the signature `0x4F` to `0xD1`.
- **Save** downloads a modified 512-byte `.bin`. Use the raw-byte editor for any other field. Always keep a backup and verify the modified dump on the bench.

The same standalone page also has a **Bosch ME7.5 95040** layout mode. It
auto-detects 512-byte ME7.5 dumps and shows the split VIN/Immo-ID layout, SKC,
cluster code, soft coding, tuner tag, P0601 DTC and flash counters. It can
toggle the immobiliser flags at `0x12` / `0x22`, edit the split VIN and Immo ID,
clear the P0601 DTC, and recalculate the 32-row 95040 checksums plus backup
rows. The ME7.5 identity editor expects the split Immo3 layout
(`VIN 0xB5/0xD0`, `Immo ID 0xDC/0xF0`); the raw editor remains available for
other layouts.

The editor does not connect to the ECU; it only reads/writes a local dump file.

## Device and access

- **Size / RAM copy:** 512 bytes (`0x000–0x1FF`), copied to RAM `0xC800–0xC9FF` (RAM address = `0xC800 + EEPROM offset`).
- **Boot read:** CPU `0x91440` (boot) calls `FUN_092a26` (file `0x12A26`), which reads `0x200` bytes into RAM `0xC800` via `FUN_0902f2`. The read is retried if RAM `0xC9FF` is not `0xFF`. `FUN_0902be` is the byte-write routine; it is a bit-banged serial interface on P2.8/P2.9.
- **Boot writes:** at `0x92AB6` the boot writes `0x00` to EEPROM address `0x1FF`; at `0x92AF4` it writes a running retry counter to EEPROM address `0x03D`.
- **Boot signature check:** `FUN_092a26` returns `RL4 = [0xC84F]` (EEPROM byte `0x04F`). CPU `0x91550` compares it with `0xD1`; `task00_init` repeats that check at `0x93540`.
- **App-side EEPROM access:** a separate I2C driver at CPU `0x8B6xx` (`0x8B620`, `0x8B7C2`, `0x8B80C`, `0x8B856`, `0x8B8DC`) uses I2C device addresses `0xA0`/`0xA1`. The diagnostic service dispatcher `FUN_08a874` can reach this path. Whether the boot and app paths address the same physical chip is unresolved.
- **Physical part:** not encoded in the flash; the serial protocol/pins and part number still need bench/hardware identification. Do not assume a specific EEPROM part from the map alone.

## Validation and repair

- The firmware validates four redundant field groups with a shared XOR check (`FUN_0900A6`): all data bytes plus the following check byte are XORed and the constant is subtracted; the field is valid when the result is zero.
- Check constants: field `0x12E` = `0x55`; key/coding (`0x131`) = `0xBA`; VIN (`0x140`) = `0xAE`; field `0x152` = `0xA5`.
- `task00_init` (CPU `0x92E8E`) runs the checks for the base field and the `+0x32` copy. `FUN_093648` can repair an invalid copy through `FUN_0935e8` → `FUN_0902be` when the other copy is valid.
- The three 16-bit immobiliser-code copies (`0x03E`, `0x042`, `0x052`) are majority-voted by `FUN_0a5352`; the code at `0x1AA` is used if nonzero.
- The boot routine also validates redundant 16-bit words with check bytes: `0x040`→`0x04E`, `0x050`→`0x05C`, `0x060`→`0x067`, `0x044`→`0x05D`, `0x046`→`0x05E`, `0x048`→`0x05F`, `0x04A`→`0x064`, `0x04C`→`0x065`, `0x062`→`0x066`, and `0x0C8`→`0x0C7`; word checks use `((lo + hi + check_offset) & 0xFF) ^ 0xDA`. The byte at `0x068` is checked at `0x069` with `((byte + 0x69) & 0xFF) ^ 0xDA`.
- An earlier map listed check byte `0x05E` for the word at `0x050`; the boot code actually uses `0x05C` for that word, and `0x05E` belongs to the word at `0x046`. The corrected set is in `eeprom_fields.csv`.
- The immobiliser state byte at `0x1B0` is copied to RAM `0xCA14→0xC394→0xC2FC`. Observed code values are `0x60` (off), `0x73` (on/accepted), `0x33`, `0x53` (invalid). The key/VIN copies are validated when the state is `0x73`/`0x33`.
- Mileage is a 31-bit little-endian value at `0x1BF–0x1C2`; bit 7 of byte `0x1C2` is a preserved flag. `km = raw / 100`, and editing preserves the flag bit.

## Complete field map

The machine-readable form is `eeprom_fields.csv` / `eeprom_fields.json`. Check-byte positions for the 2-byte and 3-byte fields and for copies are inferred from the shared XOR validation routine (the key/VIN base check-byte offsets are directly documented).

### Boot, signature and redundant fields

| Offset (hex / dec) | Size | Field | Meaning / validation | RAM / copies | Code / confidence |
|---|---:|---|---|---|---|
| 0x03D / 61 | 1 | boot_retry_counter | Running retry counter written by the boot EEPROM read routine. written by FUN_092a26 |  | 0x92AF0-0x92AF4 — verified |
| 0x040–0x041 / 64–65 | 2 | redundant_word_1 | Redundant 16-bit boot value 1 (set A; semantics unresolved). boot check byte at 0x04E |  | 0x92B66-0x92BCA — verified structure; meaning unresolved |
| 0x044–0x045 / 68–69 | 2 | redundant_word_4 | Redundant 16-bit boot value 4 (set B; semantics unresolved). boot check byte at 0x05D |  | 0x92D4C-0x92D66 — verified structure; meaning unresolved |
| 0x046–0x047 / 70–71 | 2 | redundant_word_5 | Redundant 16-bit boot value 5 (set B; semantics unresolved). boot check byte at 0x05E |  | 0x92D72-0x92D88 — verified structure; meaning unresolved |
| 0x048–0x049 / 72–73 | 2 | redundant_word_6 | Redundant 16-bit boot value 6 (set B; semantics unresolved). boot check byte at 0x05F |  | 0x92D98-0x92DAE — verified structure; meaning unresolved |
| 0x04A–0x04B / 74–75 | 2 | redundant_word_7 | Redundant 16-bit boot value 7 (set B; semantics unresolved). boot check byte at 0x064 |  | 0x92DBA-0x92DD0 — verified structure; meaning unresolved |
| 0x04C–0x04D / 76–77 | 2 | redundant_word_8 | Redundant 16-bit boot value 8 (set B; semantics unresolved). boot check byte at 0x065 |  | 0x92DDC-0x92DF2 — verified structure; meaning unresolved |
| 0x04E / 78 | 1 | redundant_word_1_check | Check byte for redundant word 1. boot check (set A) |  | 0x92B66-0x92BCA — verified |
| 0x04F / 79 | 1 | signature | Boot-gate signature byte (must equal 0xD1). compared with 0xD1 at CPU 0x91550 and 0x93540 |  | 0x91550, 0x93540 — verified |
| 0x050–0x051 / 80–81 | 2 | redundant_word_2 | Redundant 16-bit boot value 2 (set A; semantics unresolved). boot check byte at 0x05C |  | 0x92B92-0x92BA4 — verified structure; meaning unresolved |
| 0x05C / 92 | 1 | redundant_word_2_check | Check byte for redundant word 2 (set A). boot check |  | 0x92B92-0x92BA4 — verified |
| 0x05D / 93 | 1 | redundant_word_4_check | Check byte for set-B redundant word 4. boot check |  | 0x92D4C-0x92D66 — verified |
| 0x05E / 94 | 1 | redundant_word_5_check | Check byte for set-B redundant word 5. boot check |  | 0x92D72-0x92D88 — verified |
| 0x05F / 95 | 1 | redundant_word_6_check | Check byte for set-B redundant word 6. boot check |  | 0x92D98-0x92DAE — verified |
| 0x060–0x061 / 96–97 | 2 | redundant_word_3 | Redundant 16-bit boot value 3 (set A; semantics unresolved). boot check byte at 0x067 |  | 0x92B66-0x92B74 — verified structure; meaning unresolved |
| 0x062–0x063 / 98–99 | 2 | redundant_word_9 | Redundant 16-bit boot value 9 (semantics unresolved). boot check byte at 0x066 |  | 0x92E20-0x92E32 — verified structure; meaning unresolved |
| 0x064 / 100 | 1 | redundant_word_7_check | Check byte for set-B redundant word 7. boot check |  | 0x92DBA-0x92DD0 — verified |
| 0x065 / 101 | 1 | redundant_word_8_check | Check byte for set-B redundant word 8. boot check |  | 0x92DDC-0x92DF2 — verified |
| 0x066 / 102 | 1 | redundant_word_9_check | Check byte for redundant word 9. boot check |  | 0x92E20-0x92E32 — verified |
| 0x067 / 103 | 1 | redundant_word_3_check | Check byte for redundant word 3 (set A). boot check |  | 0x92B66-0x92B74 — verified |
| 0x068 / 104 | 1 | redundant_byte_068 | Redundant 8-bit boot value (semantics unresolved). boot check byte at 0x069 |  | 0x92E42-0x92E52 — verified structure; meaning unresolved |
| 0x069 / 105 | 1 | redundant_byte_068_check | Check byte for byte 0x068. boot check |  | 0x92E42-0x92E52 — verified |
| 0x0C7 / 199 | 1 | redundant_word_10_check | Check byte for word 0x0C8. boot check |  | 0x92DFE-0x92E10 — verified |
| 0x0C8–0x0C9 / 200–201 | 2 | redundant_word_10 | Redundant 16-bit boot value 10 (semantics unresolved). boot check byte at 0x0C7 |  | 0x92DFE-0x92E10 — verified structure; meaning unresolved |
| 0x1FF / 511 | 1 | boot_zeroed_byte | Boot writes zero here (and 0x1FF is the last EEPROM byte). boot write to EEPROM address 0x1FF |  | 0x92AB2-0x92AB6 — verified |

### Identity: key/coding, VIN and copies

| Offset (hex / dec) | Size | Field | Meaning / validation | RAM / copies | Code / confidence |
|---|---:|---|---|---|---|
| 0x12E–0x12F / 302–303 | 2 | field_012E | Validated 2-byte field (meaning unresolved). XOR check constant 0x55; check at 0x130 | 0xC92E; copy at 0x160 | 0x932AC — structure verified; meaning unresolved |
| 0x130 / 304 | 1 | field_012E_check | Check byte for field 0x12E. XOR check constant 0x55 |  | 0x932AC — verified check routine; offset inferred |
| 0x131–0x13E / 305–318 | 14 | key_coding | Key/coding 14-character string. XOR check constant 0xBA; base check at 0x13F | 0xC931; copy at 0x163 | 0x932BE — verified |
| 0x13F / 319 | 1 | key_coding_check | Check byte for key/coding 0x131. XOR check constant 0xBA |  | 0x932BE — verified |
| 0x140–0x150 / 320–336 | 17 | vin | VIN, 17 characters. XOR check constant 0xAE; base check at 0x151 | 0xC940; copy at 0x172 | 0x932D0 — verified |
| 0x151 / 337 | 1 | vin_check | Check byte for VIN 0x140. XOR check constant 0xAE |  | 0x932D0 — verified |
| 0x152–0x154 / 338–340 | 3 | field_0152 | Validated 3-byte field (meaning unresolved). XOR check constant 0xA5; check at 0x155 | 0xC952; copy at 0x184 | 0x932E4 — structure verified; meaning unresolved |
| 0x155 / 341 | 1 | field_0152_check | Check byte for field 0x152. XOR check constant 0xA5 |  | 0x932E4 — verified check routine; offset inferred |
| 0x160–0x161 / 352–353 | 2 | coding_word_copy_012E | Copy of field 0x12E; coding word (offset 352). copied field; check at 0x162 |  | indirect copy validation — verified copy; direct stock read not found |
| 0x162 / 354 | 1 | coding_word_copy_012E_check | Check byte for copy 0x160. XOR check constant 0x55 |  | copy validation — inferred |
| 0x163–0x170 / 355–368 | 14 | key_coding_copy | Copy of the 14-character key/coding field. copy check at 0x171 |  | FUN_093648 repair/validation — verified copy |
| 0x171 / 369 | 1 | key_coding_copy_check | Check byte for key/coding copy 0x163. XOR check constant 0xBA |  | inferred |
| 0x172–0x182 / 370–386 | 17 | vin_copy | Copy of the VIN field. copy check at 0x183 |  | FUN_093648 repair/validation — verified copy |
| 0x183 / 387 | 1 | vin_copy_check | Check byte for VIN copy 0x172. XOR check constant 0xAE |  | inferred |
| 0x184–0x186 / 388–390 | 3 | field_0152_copy | Copy of the 3-byte field 0x152. copy check at 0x187 |  | FUN_093648 repair/validation — verified copy |
| 0x187 / 391 | 1 | field_0152_copy_check | Check byte for 3-byte copy 0x184. XOR check constant 0xA5 |  | inferred |

### Immobiliser code and state

| Offset (hex / dec) | Size | Field | Meaning / validation | RAM / copies | Code / confidence |
|---|---:|---|---|---|---|
| 0x03E–0x03F / 62–63 | 2 | immo_code_copy_1 | Immobiliser-code redundant copy 1 (majority-voted with 0x042/0x052). majority vote in FUN_0a5352 |  | 0xA5352 — verified |
| 0x042–0x043 / 66–67 | 2 | immo_code_copy_2 | Immobiliser-code redundant copy 2. majority vote in FUN_0a5352 |  | 0xA5352 — verified |
| 0x052–0x053 / 82–83 | 2 | immo_code_copy_3 | Immobiliser-code redundant copy 3. majority vote in FUN_0a5352 |  | 0xA5352 — verified |
| 0x1AA–0x1AB / 426–427 | 2 | immo_code | 16-bit immobiliser code (used by task63 authentication if nonzero) | 0xCA0E -> 0xC13E | 0x9330A, 0xA5428, 0xA5506 — verified |
| 0x1B0 / 432 | 1 | immobiliser_state | Immobiliser state byte (0x60 off, 0x73/0x33 active, 0x53 invalid) | 0xCA14 -> 0xC394 -> 0xC2FC; copy at 0x1DE | 0x93274, 0x93302 — verified |
| 0x1DE / 478 | 1 | immobiliser_state_copy | Copy of the immobiliser state byte (not directly read by stock code) |  | not directly read; security report — verified presence; use indirect/unresolved |

### Data blocks and engine-facing fields

| Offset (hex / dec) | Size | Field | Meaning / validation | RAM / copies | Code / confidence |
|---|---:|---|---|---|---|
| 0x19B / 411 | 1 | block_selector | Selector byte choosing the destination slot for the 46-byte block. read as 0xC99B |  | 0x93204 — verified |
| 0x19C–0x1C9 / 412–457 | 46 | block_019C_46 | 46-byte block copied to RAM (selector 0x19B). selector chooses destination |  | 0x93204-0x9330A — verified block; semantics unresolved |
| 0x1AC–0x1AD / 428–429 | 2 | value_01AC | 16-bit value copied to engine RAM | 0xCA10 -> 0xC1CC | 0x93326 — verified access; meaning unresolved |
| 0x1AE–0x1AF / 430–431 | 2 | value_01AE | 16-bit value copied to engine RAM | 0xCA12 -> 0xC1DE | 0x93316 — verified access; meaning unresolved |
| 0x1B1 / 433 | 1 | byte_01B1 | Byte copied to RAM 0xC39A | 0xCA15 -> 0xC39A | 0x93336 — verified access; meaning unresolved |
| 0x1BF–0x1C2 / 447–450 | 4 | mileage | Mileage field: 31-bit little-endian value in 0.01 km units; bit 7 of byte 0x1C2 is a flag | 0xCA23..0xCA26 -> 0xC018..0xC01B | 0x933C4 — verified read; 4-byte field (bytes 447-450, top bit masked) |
| 0x1C6 / 454 | 1 | byte_01C6 | Nibble-swapped byte copied to RAM 0xC5B6/0xC52A | 0xCA2A | 0x9323E — verified access; meaning unresolved |
| 0x1F8–0x1FE / 504–510 | 7 | block_01F8_7 | 7-byte block copied to RAM 0xCAB6 | 0xC9F8 -> 0xCAB6 | 0x93560 — verified block; semantics unresolved |

## Byte-level coverage

`eeprom_bytes.csv` contains one row for every EEPROM offset `0x000–0x1FF` with the primary field, overlapping roles, default-init descriptor and status. Summary:

- Known-field bytes: **176** (including bytes that are also default-init destinations).
- Default-init-only bytes: **148** (initialized by the 243-entry default table, semantics unresolved).
- Unreferenced/unknown bytes: **188**.
- Unreferenced ranges: 0x000-0x031, 0x034-0x03B, 0x06A-0x06E, 0x0C0-0x0C6, 0x0CE-0x0D9, 0x0DB-0x0E6, 0x0E8-0x0F3, 0x0F5-0x100, 0x102-0x12D, 0x156-0x15F, 0x188-0x18F, 0x1D8-0x1D9, 0x1F1-0x1F3, 0x1F5-0x1F7.

The default-init destination ranges (from `eeprom_init_coverage.csv`) are:

| Range | Size | Descriptor indexes | Flags |
|---|---:|---|---|
| 0x032–0x033 | 2 | 241,242 | 0x202F |
| 0x03C–0x03D | 2 | 122,121 | 0x001A,0x2000 |
| 0x040–0x041 | 2 | 46,47 | 0x0000,0x0001 |
| 0x044–0x04E | 11 | 50,51,52,53,54,55,56,57,58,59,113 | 0x0002,0x0003,0x0004,0x0005,0x0006,0x0007,0x0008,0x0009,0x000A,0x000B,0x8000 |
| 0x050–0x051 | 2 | 48,49 | 0x0000,0x0001 |
| 0x054–0x069 | 22 | 127,128,129,130,123,124,125,126,114,115,116,117,44,45,60,61,118,119,120,112,167,168 | 0x0000,0x0001,0x000C,0x000D,0x001B,0x2000,0x8000,0x8002,0x8004,0x8006,0x8008,0x800A,0x800C,0xC01B |
| 0x06F–0x0BF | 81 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240 | 0x2000 |
| 0x0C7–0x0CD | 7 | 192,190,191,36,37,38,39 | 0x000E,0x000F,0x2000,0x20FF,0x800E |
| 0x0DA–0x0DA | 1 | 40 | 0x20FF |
| 0x0E7–0x0E7 | 1 | 41 | 0x20FF |
| 0x0F4–0x0F4 | 1 | 42 | 0x20FF |
| 0x101–0x101 | 1 | 43 | 0x20FF |
| 0x190–0x1A9 | 26 | 189,35,102,103,104,105,106,107,108,109,110,111,62,63,64,65,66,67,74,75,78,79,80,81,88,89 | 0x2000,0x207F,0x20FF |
| 0x1AC–0x1C2 | 23 | 92,93,96,97,100,131,145,146,133,134,137,139,141,142,149,150,153,154,157,159,161,163,165 | 0x0010,0x0011,0x0012,0x0013,0x0019,0x2000 |
| 0x1C6–0x1C6 | 1 | 193 | 0x2000 |
| 0x1CA–0x1D7 | 14 | 68,69,70,71,72,73,76,77,82,83,84,85,90,91 | 0x2000,0x207F,0x20FF |
| 0x1DA–0x1F0 | 23 | 94,95,98,99,101,132,147,148,135,136,138,140,143,144,151,152,155,156,158,160,162,164,166 | 0x0010,0x0011,0x0012,0x0013,0x0019,0x2000 |
| 0x1F4–0x1F4 | 1 | 194 | 0x2000 |
| 0x1F8–0x1FF | 8 | 175,176,177,178,179,180,181,182 | 0x2000,0x2055 |

## Default-initialisation path

At CPU `0x92EF6` the boot checks the RAM word at `0xC832`. If it equals `0xD0D0`, it enters a 243-entry descriptor loop at `0x92F18–0x92FB4`: descriptor table CPU `0x90402` (file `0x10402`), source table CPU `0xF1408` (file `0x71408`). Each entry produces one EEPROM byte and writes it via `FUN_0902be`. Flag bit 13 (`0x2000`) reuses the previous byte/fill; flag bit 15 (`0x8000`) reads two source bytes and computes a checksum byte. The exact runtime behavior of the full table was not observed.

The descriptor destinations cover 229 bytes at or below `0x1FF`; 14 destinations are above 0x1FF (`0xC83E–0xC83F`, `0xC842–0xC843`, `0xC84F`, `0xC852–0xC853`, `0xC86A–0xC86E`, `0xC9AA`, `0xC9D8`). Those look like RAM copies or otherwise unresolved targets and are listed in `eeprom_fields.json` under `default_init.dest_gt_0x1FF`.

## Login / SKC

The documented 512-byte EEPROM layout has **no Login key / 4-digit SKC field**. The firmware has no KWP service 0x27 handler, seed/key routine or 4-digit login constant (the app service table at CPU `0x8A814` has a zero entry for 0x27). Recovering any 4-digit login/SKC would require an external dump plus a separately verified derivation.

The flash does contain a fixed 16-bit immobiliser-code check in task62/63: `~((code | 0xA542) ^ 0x4281)` with the EEPROM code at `0x1AA` or the redundant `0x03E/0x042/0x052` triple, and the word `0x4281` at CPU `0xF33E8`. On match the state is set to `0x73` (or `0xF3` if the variant bit is set). This is not KWP 0x27 and is not a user login code.

## Sample-file warning

Do not use an unrelated 512-byte sample dump as a CK EEPROM image: its signature byte at `0x04F` may be `0xFF` (the boot-required value is `0xD1`) and its check bytes may be unpopulated. Verify the signature and checks before use.

## Files

| File | Contents |
|---|---|
| `eeprom_editor.html` | Standalone browser-based 512-byte EEPROM editor (field display, edits, checksum repair, immobiliser off/on, save). |
| `eeprom_fields.json` | Full machine-readable map metadata, fields, validation and default-init data. |
| `eeprom_fields.csv` | One row per field (55 fields). |
| `eeprom_summary.json` | Coverage counts and unreferenced ranges. |
| `eeprom_bytes.csv` | Every EEPROM offset `0x000–0x1FF` with its primary/overlapping field, default-init status and unknown flag. |
| `eeprom_init_descriptors.csv` | 243 default-init descriptors (dest, flags, source offset/CPU). |
| `eeprom_init_coverage.csv` | Contiguous default-init destination ranges (≤0x1FF) with descriptor indexes/flags. |
| `eeprom_call_graph.csv` | Direct call graph for the EEPROM read/write/repair path. |
| `../security/security_login.md` | Full analysis, code evidence and unresolved items. |
| `../tools/build_eeprom_map.py` | Reproduction script for the field/byte maps. |

## What is still unknown

- Actual EEPROM contents, and the physical EEPROM part / whether the boot and app drivers use the same chip.
- Semantics of the 2-byte field `0x12E` and its copy at `0x160` (the coding word), the 3-byte field `0x152`, the redundant words `0x040`, `0x044`, `0x046`, `0x048`, `0x04A`, `0x04C`, `0x050`, `0x060`, `0x062`, `0x0C8`, the byte at `0x068`, the 46-byte block `0x19C–0x1C9`, the 7-byte block `0x1F8–0x1FE`, and the fields `0x1AC`, `0x1AE`, `0x1B1`, `0x1C6`.
- The 14 default-init descriptors whose destinations exceed the 512-byte range.
- The exact Login key / 4-digit SKC derivation.

The maps record these as unresolved/absent rather than inventing meanings.
