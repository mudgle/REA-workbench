# Quiet 125549 donor + FullSweep comparison

Source: `3b0920/3B0920829A__KOMBI_WEGFAHRSP_VDO_V04_WVWXXXXXXXXXXXXXX_____VWZ7Z0C8222155.bin`
SHA-256: `56EC1B4CE7F051081FFE970F41C74E9A2F05E371DB831E4BEE73C20C1894C1C5`
Factory patch: `8D 96 44 00 00 AE` (valid, 5 records, ROM ID 00AE)
Keys: both key slots populated.

## Sound-off modifications applied to the quiet test images

- `0x204..0x207 <- 00 00 00 00` (both frequencies and both volumes zero)
- `0x208 <- 00` (gong-style byte)
- `0x217` bit 3 cleared (speed warning off)
- `0x221` bit 0 cleared (forgotten-light warning already off)
- `immo_msg_off`: keycount high nibble cleared at `0xC8..0xCA`;
  immobilizer status bytes `0xCB..0xCD` set to `0x16` (message/beep flag)

Candidate files:

- `analysis/candidates/VWK503MH_00AE_125549_quiet_stock.bin`
  SHA-256 `D16398167D1662EFF31452CF1B584964840F07E1AC34B3EE86A2D1F20D9B756A`
  (factory patch intact, no sweep, no no-immo record)
- `analysis/candidates/VWK503MH_00AE_125549_quiet_full_sweep.bin`
  SHA-256 `0406BF19C31F22AD2DA5AF67173C3B0AC96AE2CC889BBFD4DA2DB4166D37DAE9`
  (same baseline + unmodified 380-byte hayperek FullSweep block)
- `analysis/candidates/VWK503MH_00AE_125549_quiet_full_sweep_block.bin`
  (the 380-byte FullSweep block only)

## Bench sequence

1. Flashed `quiet_stock.bin`, full 2048-byte read-back matched.
   User power-cycled: cluster started normally, no sound, lamps behaved
   normally.
2. Flashed `quiet_full_sweep.bin` (full EEPROM). Immediate read-back differed
   only at four bytes the cluster rewrites itself (`0x14A`, `0x14B`, `0x150`,
   `0x153`); the patch block was intact and valid (`F4 16 60 01 00 AE`).
3. User power-cycled: **no sweep, no sound, but immobilizer and coolant
   lamps became constantly on**.
4. Restored `quiet_stock.bin`; full 2048-byte read-back matched exactly.
   User power-cycled and confirmed normal and silent again.

Conclusion: the populated-key donor EEPROM behaves normally without the
sweep block. Adding the published unmodified hayperek FullSweep block makes
the warning mask go steady instead of sweeping. This is not caused by blank
key slots, malformed block/checksum, or the no-immo record (that record was
not present in this test).

## Resolution (same session)

The blocked FullSweep was traced to two state gates in the loaded sweep
code: `$0F24=01` and `$0CC1=FF`. Clearing both live in RAM made the sweep
start and complete (lamps then returned to normal). The block was rebuilt
to initialize these gates itself; that auto-trigger FullSweep ran on a
normal power-cycle. Adding the `0148D8 <- 00` serializer record to it then
gave the confirmed final result: automatic sweep, silent, and immobilizer
LED off after the sweep.

See `analysis/fullsweep_trigger_fix.md` for the mechanism and final files.
