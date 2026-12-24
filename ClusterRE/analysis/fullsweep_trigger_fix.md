# VWK503MH 00AE FullSweep auto-trigger fix — verified

## Final result

Final EEPROM candidate (for the clean 3B0920829A donor):
`analysis/candidates/VWK503MH_00AE_125549_quiet_full_sweep_autotrigger_no_immo.bin`

Final 384-byte patch block:
`analysis/candidates/VWK503MH_00AE_125549_quiet_full_sweep_autotrigger_no_immo_block.bin`

After flashing the final EEPROM and a normal power-cycle the user confirmed:

- full needle/LED sweep runs automatically, without any K-line RAM writes
- immobilizer warning LED is off after the sweep (it may light during the sweep)
- the cluster is silent
- lamps return to normal after the sweep

SHA-256 of the final full EEPROM (2048 bytes):
`32D957A56D608F962703B097F4CC4A8A5E9C8725B3A321AE4EE2D1BFCC2DC886`

SHA-256 of the final block (384 bytes):
`A80BF4D062824CC39D13AB64661DE6332EBF2A68BB712CD3E37FCE65EAAAC9FF`

## Why stock FullSweep was not running

Stock full_sweep block: header `F4 16 60 01 00 AE`, 352-byte code, 22-byte data,
loaded in RAM at `0x0E83`.

After a failed boot, live RAM read via K-line:

- `$0F24 = 01` — the sweep flag; only cleared by the hook after seeing `X=0x0E`
- `$0F25 = 00`
- `$0CC1 = FF` — the sweep step counter, outside the required `0..2` range
- `$0B37 = 1E` — its table at `0x54E7` gives `X=0x08` (a valid trigger value)
- `$008A = 0E` — the run state gate is satisfied

Clearing `$0F24` and `$0CC1` live in RAM with WriteRAM made the sweep start
immediately. It completed and the lamps returned to normal. Afterward:
`$0F24=00`, `$0F25=01`, `$0CC1=FF`, `$0B37=1E`, `$008A=0E`.

This proves the sweep code was installed and functional; only the two
initial state gates were blocking it on the bench.

## Auto-trigger changes to the FullSweep block

The block loads code into RAM at `0x0E83` and initializes its own data bytes.
Relative to the stock FullSweep block, only five code bytes change:

1. Initial `$0F24` data byte: `01 -> 00`
   (block offset `0xA7`; this is the byte at runtime address `0x0F24`)
2. Code at runtime `0x0EA6..0x0EA9`:

   ```text
   before: C0 03 B0 E6   CPY #$03 ; BCS $0E90
   after:  A8 9C C1 0C   TAY      ; STZ $0CC1
   ```

   When the preceding `LDA $0F25` gets zero and the BNE is not taken, A is
   zero. `TAY` therefore makes Y=0, and `STZ $0CC1` resets the sweep step
   counter. Execution continues at `0EAA` with the normal `CPX #6/#8/#1E`
   trigger checks. With `$0B37=1E` the table gives X=8, which hits the
   normal trigger path.

After the first successful trigger `$0F25` becomes 1, so this replacement
code is bypassed and the normal sweep state machine runs. A power-cycle
reloads the block's initial values (`F24=0`, `F25=0`), so it sweeps again
on the next start.

Final block header: `10 1A 60 01 00 AE`
(352-byte code, 26-byte data, six records, trailer `00 7F`).

Records in the final block:

```text
0055F9 <- 4C
0055FA <- 83
0055FB <- 0E
014659 <- 26
01465A <- 0F
0148D8 <- 00    (our verified no-immo-LED serializer record)
```

The final block is the auto-trigger 380-byte block plus the 4-byte
`0148D8 <- 00` record; H1 data length grows from 22 to 26, H0 is recomputed
to 0x10.

## Sound-off settings in the final EEPROM

The final EEPROM is the clean `WVWXXXXXXXXXXXXXX / VWZ7Z0C8222155` donor
with both key slots populated. Sound-related settings were changed before
the sweep block was applied:

- `0x204..0x207 = 00 00 00 00` (both beep/gong frequencies and volumes zero)
- `0x208 = 00` (gong-style byte)
- speed warning bit 3 of `0x217` cleared
- forgotten-light warning bit 0 of `0x221` cleared (was already zero)
- `immo_msg_off`: keycount high nibble cleared at `0xC8..0xCA`, immobilizer
  status bytes `0xCB..0xCD` set to `0x16` (message/beep flag)

The user confirmed the cluster is silent.

## Other useful control results

- clean quiet 125549 donor with factory patch only: normal silent operation
- stock 380-byte hayperek FullSweep on that donor: no sweep, steady
  immobilizer + coolant lamps (this is the blocked-gates state)
- clearing only `$0F24` + `$0CC1` live: sweep starts and completes
- auto-trigger block: sweep runs automatically on power-cycle
- auto-trigger block + `0148D8<-00` record: sweep works and immobilizer LED
  stays off after it; sound stays off

The final candidate is now flashed and confirmed on the user's cluster.
