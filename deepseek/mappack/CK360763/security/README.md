# CK 360763 — security/login/EEPROM evidence

The full report is `security_login.md` (copied from the research task). It
contains the code addresses, pointer chains, EEPROM field map and unresolved
items. A dedicated, byte-level EEPROM map (field table, all 512 offsets, copies,
checks, default-init coverage and access paths) is in `../eeprom/README.md`.
A standalone browser editor for 512-byte EEPROM dumps is in
`../eeprom/eeprom_editor.html`.

Supporting machine-readable files:

| File | Contents |
|---|---|
| `eeprom_field_map.csv` | EEPROM offsets, RAM copies, sizes and first code use. |
| `eeprom_call_graph.csv` | Direct call edges in the boot/EEPROM path. |
| `eeprom_init_descriptors.csv` | Default-EEPROM descriptor table entries. |
| `immo_records.json` | Timing-block structure and the correction to the earlier "flash immo record" claim. |
| `immo_record_readers.csv` | All readers of the 0x72FBC/0x52FBC timing block. |
| `checksum_layout.csv` | Stored vs computed rolling checksums for the 11 ends. |

Key results:

- The flash is not the source of vehicle identity or immobiliser data. Boot
  `0x91440` calls `FUN_092a26`, which reads 0x200 bytes from an external serial
  EEPROM into RAM `0xC800–0xC9FF`; `FUN_0902f2` is the block read and
  `FUN_0902be` is the bit-banged byte write on P2.8/P2.9.
- EEPROM fields (hex/decimal): key/coding 0x131/305 and 0x163/355; VIN
  0x140/320 and 0x172/370; coding word 0x160/352; immobiliser byte 0x1B0/432
  and 0x1DE/478; mileage 0x1BF–0x1C2/447–450; signature byte 0x4F/79.
- The real immobiliser state is EEPROM 0x1B0 → RAM `0xCA14→0xC394→0xC2FC`
  (`0x60` off, `0x73` on/accepted, `0x33`, `0x53` invalid).
- The "flash-side immobiliser records" at `0x52FC4`/`0x72FC4` are fields of a
  timing block at `0x52FBC`/`0x72FBC`, not state flags. The suite's heuristic is
  not valid for CK.
- Task62/63 implement a fixed 16-bit immobiliser code check:
  `~((code | 0xA542) ^ 0x4281)`; on match they set state 0x73 (or 0xF3 when the
  variant bit is set). It is not KWP service 0x27.
- No KWP 0x27 handler, seed/key routine, 4-digit SKC or login string is in the
  512 KiB flash. VAGSuite's "Login key" is external/tool-side.
- CPU `0x91550` is an EEPROM signature check (`0x4F == 0xD1`), not the flash
  checksum gate (`0x914D0`).

The report's final section lists the evidence files, confidence levels and the
exact external data (EEPROM dump, original mask ROM, bus capture) needed for the
remaining questions.
