# `testeeprom.bin` check

File: `roms/VWK503MH_3B0920829A_SW0900_2026-12-24/testeeprom.bin`
Size: 2048 bytes
SHA-256: `D90F5B7950822114D367D9D397194018A322CFAE61230983B30B3DB81132D7D1`

## Patch block

At EEPROM `0x4F6`:

```text
3E 0E 14 02 00 AE
```

- H0 `0x3E` valid
- H1 `0x0E`: data length 14, always-install clear
- H2/H3 `0x14 0x02`: code length 532
- ROM ID `00AE`
- data: 3 records, trailer `00 0F`
- records: `0055F9 <- 4C`, `0055FB <- 0F`, `01465A <- 10`

This block is byte-for-byte equal to the stock 552-byte `led_sweep` block
from the sweep catalog (DDE LED staging), not the 380-byte hayperek
FullSweep block. It contains no `0148D8 <- 00` serializer record, so it has
no no-immo-LED fix.

## EEPROM identity caution

This is not the same EEPROM as the original cluster dump from VIN
`...272126`:

- VIN field at 0x110 is all `X` (0x58)
- immobilizer ID = `VWZ7Z0C8765258`
- key slots at 0x70..0x77 and 0x90..0x97 are all FF (empty)
- coding reported by the cluster after loading it: 00115 (original was 05115)
- differs from the original EEPROM in 787 bytes

The other new file `3B0920829A__...WVWXXXXXXXXXXXXXX... (2).bin` contains the
same 552-byte sweep block and differs from `testeeprom.bin` in 182 bytes
outside the patch block (VIN, immo ID, keys, other adaptation fields).

## Live test

- The stock 552-byte led_sweep block with H1 bit 7 set (always install,
  H1=0x8E, H0 remains 0x3E because the high bit is excluded from the sum)
  was flashed at `0x4F6` and the 552-byte read-back matched.
- After power-cycle the user reported: **same failure, the LED sweep still
  does not run.**
- The original `testeeprom.bin` sweep block (H1=0x0E) was restored and its
  read-back matched.
- After a further power-cycle with that test EEPROM/block installed, the user
  saw **steady** immobilizer and coolant lamps instead of the earlier
  flashing behavior. The full last-known-good EEPROM (original cluster data
  plus the simple `0148D8 <- 00` serializer record) was restored, its full
  2048-byte read-back matched, and the user confirmed normal behavior again:
  immobilizer LED off, coolant warning blinking.

Conclusion: the always-install bit is not the blocker. The file's sweep
block is structurally valid and identical to the stock block. A stock
FullSweep block also failed on the bench earlier, so sweep activation is
still unresolved on this bench cluster. The current cluster has been returned
to the verified simple LED-off EEPROM.

Temporary test artifact:
`analysis/candidates/VWK503MH_00AE_led_sweep_always_stock_block.bin`
(not a recommendation; marked failed)
