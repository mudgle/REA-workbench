VWK503MH 00AE candidate: stop the immobilizer warning lamp without touching gauge or other warning bits.

Original full EEPROM:
  roms/VWK503MH_3B0920829A_SW0900_2026-12-24/VDO-3B0920829A-VWK503MH-SW09.00-ROMID-00AE-EEPROM.Bin

Candidate full EEPROM:
  VWK503MH_00AE_no_immo_led_candidate.bin
Candidate 100-byte patch block (EEPROM offset 0x4F6):
  VWK503MH_00AE_no_immo_led_patchblock.bin

What it changes:
  Adds one ROM patch-module record: physical 0x0148D8 <- 0x00.
  In the main-ROM mapped view this is bank-2 CPU 0x00C8D8, the immediate
  operand of "LDA #$04" at 0x00C8D7.  That LDA feeds "TSB $0ACA" at 0x00C8D9.
  The serializer C805 tests CAF bit 6 (0x40) and uses it to set bit 2 (0x04)
  of the 16-bit warning mask A=0x0ACA.  The actuator-test code for
  "Immobilizer Warning" (actuator code 0x0F) sets CAF bit 6.  The candidate
  makes that copy write 0x00 instead of 0x04, so the immobilizer mask bit is
  never set.  It does not patch the source warning flag 0x0C25 and should
  leave other lamp bits untouched.

Patch header change:
  original: 8D 96 44 00 00 AE (code 68, data 22, 5 records)
  new:      F2 9A 44 00 00 AE (code 68, data 26, 6 records, checksum recomputed)
  new data trailer: 00 7F

Validation performed:
  - parse_patch_bytes(...) valid
  - 6 records, trailer 00 7F exact
  - code bytes unchanged
  - only 8 EEPROM bytes differ, all inside 0x4F6..0x559

Status: BENCH VERIFIED. Flashed the 100-byte block at EEPROM 0x4F6, read it
back (identical), then power-cycled the cluster. The immobilizer warning LED
is off; the coolant warning still blinks. To revert, flash the original
2048-byte EEPROM back and power-cycle.
