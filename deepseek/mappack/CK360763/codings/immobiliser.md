# CK 360763 — immobiliser: correction and actual state/logic

This file corrects an earlier misidentification. The bytes at file `0x52FC4` /
`0x72FC4` are **not** flash-side immobiliser records. The full analysis is in
`../security/security_login.md`.

## What the 0x52FC4/0x72FC4 bytes really are

- The real 16-bit parameter block starts at file `0x52FBC` / `0x72FBC` (CPU
  `0xD2FBC` / `0xF2FBC`). The pointer table entry at CPU `0xF138A` (file
  `0x7138A`) holds `0x2FBC`; with DPP0=0x3C this resolves to `0xF2FBC`.
- The bytes `70 17 70 17 30 75 08 00 2C 01 08 00 …` begin at block+8
  (`0x72FC4`/`0x52FC4`). As 16-bit little-endian fields they are:

  | block offset | CPU address | value |
  |---:|---:|---:|
  | +0x08 | `0xF2FC4` | `0x1770` |
  | +0x0A | `0xF2FC6` | `0x1770` |
  | +0x0C | `0xF2FC8` | `0x7530` |
  | +0x0E | `0xF2FCA` | `0x0008` |
  | +0x10 | `0xF2FCC` | `0x012C` |
  | +0x12 | `0xF2FCE` | `0x0008` |
  | +0x14 | `0xF2FD0` | `0xCC05` |
  | +0x16 | `0xF2FD2` | `0x1770` |

- The byte called "state at record+9 = `0x01`" is the **high byte of the 16-bit
  timeout `0x012C`** at block+0x10. No code reads it as a byte or compares it
  with `0x01`/`0xFF`, and the block has no writers. Code reads it as timing
  values and as configuration bytes (for example the `0xCC` at block+0x15,
  compared with `0x27` at task62 init). Readers include task62, task63, task59
  and several helper functions; full reader list is in
  `../security/immo_record_readers.csv`.
- The suite's `mm_core.immoHits`/`immoSet` heuristic targets this byte. Treat its
  "flash-side immobiliser" toggle as **not valid for CK** until the suite is
  reworked; changing block+9 changes the high byte of the timeout, not an
  immobiliser state.

## The real immobiliser state: external EEPROM byte 0x1B0

The flash boots by reading a 512-byte external serial EEPROM image into RAM
`0xC800–0xC9FF` (boot CPU `0x91440` → `FUN_092a26`; read routine `FUN_0902f2`;
byte write `FUN_0902be`, bit-banged on P2.8/P2.9).

- EEPROM byte **0x1B0** (VAGSuite decimal 432; copy at 0x1DE) is copied to RAM
  `0xCA14`, then `0xC394`, then the live status `0xC2FC`.
- `task00_init` accepts `0x73` / `0x33` as immobiliser present/active, uses
  `0x60` as the off value, and writes `0x53` if the key/coding/VIN consistency
  check fails.
- `0xC2FC` is the live immobiliser status used by tasks 62/63. Observed code
  values include `0x60` (off), `0x73` (on/accepted), `0x33`, `0x53` (invalid),
  `0x0F` and `0xF3`. The code does not use `0x01` or `0xFF` as a state value.

VAGSuite's EEPROM editor's 0x60-off / 0x73-on model agrees with this flash code.
The actual EEPROM contents are not in the 512 KiB flash.

## Immobiliser authentication code (fixed 16-bit check)

The actual immobiliser code check is in task63 (and related task62 paths), not a
KWP seed/key exchange:

- Code derived from EEPROM offset 0x3E/0x42/0x52 (redundant triple, majority
  voted) or 0x1AA (loaded into `0xC13E`) is transformed and compared.
- `FUN_0a5506` computes `0xCE84 = ~((code | 0xA542) ^ 0x4281)`, where the word
  `0x4281` is stored at CPU `0xF33E8` (file `0x733E8`).
- `FUN_0a55fc` builds a 32-bit value from four received bytes, shifts left one
  bit, and compares the high 16 bits to `0xCE84` around CPU `0xA5668`.
- On match it sets the live status to `0x73` (or `0xF3` if CPU `0xF101A` bit 0
  is set; in CK it is 0) and invokes the message helper `0x96A12`.
- This is a fixed 16-bit code check, not KWP service 0x27 and not a generated
  seed/key exchange. The peer/message semantics are unresolved.

## Login / SKC

No `LOGIN`, `SKC`, `VIN`, `SEED`, `KEY`, `IMMO` or vehicle-identity ASCII string
exists in the 512 KiB flash, and no KWP service 0x27 handler is present. The app
service dispatcher `FUN_08a874` uses a descriptor table at CPU `0x8A814` with a
zero entry for 0x27; populated entries cover 0x10, 0x11, 0x12, 0x1C and 0x20.
VAGSuite's "Login key"/4-digit immobiliser login/SKC is a tool-side/external
EEPROM item; the flash contains no such value. To recover a vehicle's actual VIN,
key/coding, code, immobiliser state or mileage, dump the external EEPROM.

## Related files

- `../eeprom/README.md` — full 512-byte external-EEPROM map (fields, copies, checks, access paths).
- `../security/security_login.md` — full report with code addresses and evidence.
- `../security/eeprom_field_map.csv` — EEPROM field/RAM/first-use table.
- `../security/immo_record_readers.csv` — all readers of the timing block.
- `../security/immo_records.json` — timing-block structure and correction data.
- `../codings/variant_codings.md` — codeblock/variant caveats and EEPROM layout.
- `../docs/CHECKSUM_TABLES.md` — VAGSuite's EEPROM field table.
