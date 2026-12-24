# VWK503MH 00AE dump analysis — 2026-12-24

Files analysed from `roms/VWK503MH_3B0920829A_SW0900_2026-12-24/`.

## Verified dump identity and hashes

- Main ROM: 155,648 bytes (`0x26000`) = bank-0 `0x02000–0x07FFF` (24 KiB)
  followed by four 32 KiB banks `0x18000–0x1FFFF`, `0x28000–0x2FFFF`,
  `0x38000–0x3FFFF`, `0x48000–0x4FFFF`.
- The 152 KiB combined file equals the concatenation of all five original
  bank files (verified byte-for-byte).
- At CPU/bank-0 offset `0x2100`: `56 57 4B 35 30 33 4D 48 00 09` =
  `VWK503MH\0\t`, then `13 0B 02 0D 37 03` and `VW/Sk MH ROM-Maske  `.
- `SHA256SUMS.txt` in the dump folder now records the actual SHA-256 of
  every full file. The main-ROM SHA-256 is
  `39A5B2C79EDAE7CCD9C13D43485BA607FB5965464511FF7EDEC7E4206DFF22F0`.
- The hashes in the supplied `MEMORY-MAP.tsv` do **not** match the full
  files. They are presumably hashes of the tool's probe/sample reads, not
  of the finished dumps; do not use them as full-file checksums.

## Important: this is the runtime-patched ROM view

The supplied EEPROM's factory patch at `0x4F6` is valid:

```text
header  8D 96 44 00 00 AE
code    68 bytes
data    22 bytes
always  true
```

Its five ROM replacement records are:

| physical ROM address | replacement |
|---:|---:|
| `0x010652` | `0x83` |
| `0x010653` | `0x0E` |
| `0x0136E9` | `0x0F` |
| `0x016685` | `0xA3` |
| `0x016686` | `0x0E` |

All five bytes in the supplied main-ROM dump are already equal to those
replacement values. The CDC16xxF-E memory-patch module applies such bytes
in real time, so this dump is the CPU's patched view, not raw unpatched
flash. The known sweep patches also expect the factory-patch setup, so
keep this in mind when comparing stock-byte assumptions. We do not yet
have the raw unpatched ROM bytes.

## VWK503 RAM map observed in this dump (not the VWK501 map)

The old `romrefs` defaults and `vdocluster/VdoCluster.cs` addresses come
from VWK501. In this VWK503 RAM snapshot the immobilizer block is shifted:

| Field | VWK503 address in this RAM dump | evidence |
|---|---:|---|
| Access copies | `0x157C`–`0x1581` | `A6 84 A6 84 A6 84` |
| Key-count copies | `0x1586`–`0x1588` | `22 22 22` |
| Immo-status copies | `0x1589`–`0x158B` | `06 06 06` |
| Immo ID in RAM | `0x159E`–`0x15AB` | `VWZ7Z0C8800531` |
| SKC in RAM | starts `0x15AC` | `8E 09` |
| Immo key in RAM | starts `0x0140` | first 7 bytes `75 50 E0 49 92 99 AC` |
| Key material | `0x0100`–`0x0127` | split/transposed layout, not the contiguous 8-byte list from the VWK501 notes |

The EEPROM is separate and follows the VWK503 layout documented earlier
(keys at `0x070`, status at `0x0CB`, etc.).

## Firmware: immobilizer-warning state flag

Bank-0 function `0x77A0` is the immobilizer-warning predicate. It reads
bit 0 of RAM `0x0C25` and returns it in carry:

```text
0077A0  LDA #$01
0077A2  BIT $0C25
0077A5  BNE -> SEC
0077A7  CLC
0077AB  RTS
```

In the supplied RAM snapshot `$0C25 = 0x01` and `$0B38 = 0x01`: the
warning flag is currently set.

Bank-1 function `0xFB77` sets the flag:

```text
00FB77  JSR $5F7D          ; returns 0xFF if bit0 of $0B38 is set, else 0
00FB7A  TAX
00FB7B  BEQ $FB82
00FB7D  LDA #$01
00FB7F  TSB $0C25          ; set bit 0
00FB82  JSR $77A0
00FB85  BCC $FB96
00FB87  JSR $DF6D          ; handlers follow
00FB8A  JSR $BA3B
00FB8D  JSR $817A
00FB90  JSR $F352
00FB93  JSR $EEAA
00FB96  RTS
```

The handlers reached when the flag is set update immobilizer status/message
state. Separately, code at `0x4A45`/`0x4A50` uses the same predicate to
toggle U5D (`0x1FC4`) bit 1; that path is in the warning/chime logic (and
may be the buzzer), so do not assume that bit is the LED without a bench
measurement.

The built-in actuator-test dispatcher gives an independent confirmation
that `$0C25` bit 0 is the Immobilizer Warning state:

- actuator jump-pointer table: CPU bank-1 `0xE652`
- actuator ID table: CPU bank-1 `0xE68B` (16-bit IDs such as `0x01F6`)
- index 12 = **Immobilizer Warning**, response ID `0x01F6`, callback `0xE70C`
- callback `0xE70C` calls `$77A0` and returns A=1 iff `$0C25` bit 0 is set

Early idea, now ruled out: clearing `$0C25` bit 0 or changing the immediate
of `LDA #$01` at bank-1 `0xFB7D` is not a reliable LED fix. The live test
showed `$0C25 = 0` while the immobilizer LED kept blinking; the CAF warning
mask (below) still had its immobilizer bit set from other conditions.

## Bench results (live cluster on COM4)

- The cluster's built-in actuator list was enumerated: Tachometer, Coolant
  Temp Gauge, Fuel Gauge, Speedometer, Segment Test, Glow Plug Warning,
  Coolant Temp Warning, Brake Pad Warning, Low Fuel Warning, Oil Pressure
  Warning, Oil Level Warning, Low Washer Fluid Warning, Immobilizer
  Warning, Brake Warning, Gong, Chime, End.
- The actuator jump table at CPU bank-1 `0xE652` and ID table at `0xE68B`
  map index 12 to Immobilizer Warning (`0x01F6`) with callback `0xE70C`.
- Read-only comparisons showed that memory reads reset the actuator
  sequence to Tachometer. Treat earlier register snapshots taken after
  many reads as ambiguous unless the sample is the first read.
- With the immobilizer LED observed flashing, RAM `0x0C25` was changed
  from `0x01` to `0x00` using the K-line WriteRAM command and read back
  as `0x00`. The LED stayed on/flashing. The warning flag was restored
  to `0x01` afterward. This shows `$0C25` bit 0 is not a sufficient
  LED-off control (it may still be the message/beep warning state).
- Attempting to clear U5D bit 1 (`RAM 0x1FC4` `0xF6`→`0xF4`) made the
  cluster stop answering on COM4. A power cycle restored normal
  communication. Do not touch U5D/`0x1FC4` in live experiments; that
  register path is not a harmless LED-only bit.

## Verified LED path

The actuator test gives the clean mapping. The code in bank-2 `0xA164`
(the CAF warning-mask builder) handles the actuator test when `$0827` is
nonzero. It uses `$082B`, which gets its per-test code from the table at
bank-1 `0xE678` (02, 03, 04, 05, 07, 08, 09, 0A, 0B, 0C, 0D, 0E, 0F,
10, 11, 12, 13, 14). Immobilizer Warning is index 12, so its code is
`0x0F`:

```text
00A47A  CPX #$0F
00A47C  BNE ...
00A47E  LDA #$40
00A480  TSB $0CAF
```

That sets bit 6 of warning mask `CAF`. The same builder can also set CAF
bit 6 from other inputs (and clear/set it in its blink logic), which is
why clearing `$0C25` did not extinguish the lamp.

Bank-2 function `0xC805` converts CAF into the 16-bit serial warning-lamp
mask at RAM `0x0AC9`/`0x0ACA`:

```text
00C8D0  LDA #$40
00C8D2  BIT $0CAF
00C8D5  BEQ $C8DC
00C8D7  LDA #$04
00C8D9  TSB $0ACA
```

So Immobilizer Warning is **`0x0ACA` bit 2**. Sampling the live, blinking
cluster showed the two complementary states `AC9=0x99, ACA=0x44` and
`AC9=0x91, ACA=0x40`; the `0x04 → 0x00` change is the immobilizer bit.
The other toggling bit (`AC9` bit 3, controlled by CAF bit 1) belongs to
the coolant-temperature warning, which stayed on because the coolant
sensor is disconnected.

## Verified fix

Patch one immediate in the serializer:

- CPU bank-2 address: `0xC8D8`
- mapper-visible address: `0x2C8D8`
- physical ROM address: `0x0148D8`
- original byte: `0x04` (LDA #$04)
- patch byte: `0x00` (LDA #$00)

With `A=0`, the following `TSB $0ACA` cannot set the immobilizer mask
bit. It does not change the source warning state, the gauge logic, or any
other mask bit.

The supplied EEPROM's factory patch block was extended with a sixth
record `0x0148D8 <- 0x00`. The code stays intact (68 bytes); the data
length grows from 22 to 26 and the patch trailer becomes `00 7F`:

```text
original header: 8D 96 44 00 00 AE
new header:      F2 9A 44 00 00 AE
new record:      01 48 D8 00
new trailer:     00 7F
```

Candidates and the block image are in `analysis/candidates/`.

**Bench verified on COM4** after flashing the 100-byte patch block at
EEPROM `0x4F6` and power-cycling:

- the EEPROM block read back identically to the candidate;
- the **immobilizer warning LED is off**;
- the coolant warning still blinks as expected.

The full original EEPROM remains the restore image.

## How this compares with the sweep patches

The sweep patches are different tools, not alternative implementations of
the same fix. All of them replace the whole factory patch block at
EEPROM `0x4F6`, while this fix extends that block with one more record.

| Variant (VWK503 00AE) | Block | Code/data/records | Gauge needles | Drives warning mask directly |
|---|---:|---:|---|---|
| this LED-off fix | 100 B | 68 / 26 / 6 | no | only the original CAF path, with bit 2 blocked |
| `needle_sweep` (Graeme/Bodie) | 452 B | 420 / 26 / 6 | speedometer + RPM | no `0x0AC9`/`0x0ACA` references |
| `full_sweep` (hayperek "Led FullSweep") | 380 B | 352 / 22 / 5 | all four needles | yes, table-driven `STA $0AC9/$0ACA` |
| `led_sweep` (552-byte "LED staging") | 552 B | 532 / 14 / 3 | not established here | yes, table-driven `STA $0AC9/$0ACA` |

Details that matter:

- The factory block had the H1 always-install bit set. Our new header
  (`F2 9A 44 00 00 AE`) keeps it set. The published sweep blocks use H1
  bit 0 clear, so they have different installation/reset timing.
- Applying any sweep with the normal tool overwrites the whole factory
  patch block and therefore removes this verified LED fix. They are not
  additive as currently shipped.
- A merged `full_sweep` or `led_sweep` candidate could be made by adding
  our record and making it the sixth/fourth record (within the documented
  1–6 record limit). `needle_sweep` already uses six records; adding ours
  would need a seventh, which is only in the "possibly up to 10" range.
- `full_sweep` and `led_sweep` set `0x0ACA` directly from tables whose
  values include bits `0xC5`, `0xC7`, `0xE7`, `0xEF` — all have bit 2 set.
  So the stock sweeps intentionally light the immobilizer LED during the
  sweep. That is acceptable for the requested behavior: the LED may light
  during the sweep, but must be off during normal operation afterward.
- `needle_sweep` has no `0x0AC9`/`0x0ACA` references and therefore does
  not conflict with the lamp logic at runtime; only the shared factory
  block conflicts at install time.

## Merged sweep candidates (generated)

Two merged candidates were generated and statically validated on disk under
`analysis/candidates/`:

- `VWK503MH_00AE_led_sweep_no_immo_led_*` — the 552-byte LED staging block
  becomes 556 bytes, 4 records, header `73 12 14 02 00 AE`.
- `VWK503MH_00AE_full_sweep_no_immo_led_*` — the 380-byte full sweep block
  becomes 384 bytes, 6 records, header `59 1A 60 01 00 AE`.

Each is the unmodified stock sweep code/table block plus our
`0148D8 <- 00` record. The sweep tables were deliberately left untouched,
so the immobilizer LED may light during the sweep; once the sweep returns
to the normal C805 path, the patched serializer no longer sets its mask bit.
These are statically validated but not yet bench-tested. See
`analysis/candidates/VWK503MH_00AE_MERGED_SWEEPS_README.txt`.

### Follow-up address correction and first bench attempt

Follow-up disassembly shows the VWK503 sweep code is loaded at RAM
`0x0E83` (the stock hooks land on valid instruction starts there). The
earlier table addresses derived from a `0x0E7C` base were wrong. The
merged candidates actually written to disk do not modify any sweep tables,
so this does not affect them.

The 556-byte merged `led_sweep` block was flashed at EEPROM `0x4F6`; its
556-byte read-back matched exactly. After power-cycle the result was NOT
a working sweep: the speedometer twitched briefly and stopped, the sweep
did not run, and the traction-control lamp stayed lit. The prior verified
simple-fix EEPROM (2048 bytes) was restored, read-back verified, and
power-cycled; the immobilizer LED was off again, the coolant warning kept
blinking, and the traction-control lamp went out.

The user then tried a 30-second key-off cycle; the merged `led_sweep` still
did not run. That makes a simple missing-RPZD explanation unlikely.

The 384-byte merged `full_sweep` block was then flashed at EEPROM `0x4F6`
and read back identically. It failed the same way: the speedometer twitched
briefly, the sweep did not run, and the traction-control lamp stayed lit.
The user tried both an ordinary power-cycle and a 30-second power-off.
The verified simple-fix EEPROM was restored again, its full 2048-byte
read-back matched, and after another power-cycle the cluster was confirmed
normal: immobilizer LED off, coolant warning blinking, traction-control
lamp off.

Both merged candidates are therefore **not bench-verified and did not
deliver a sweep on this cluster**. Because both fail identically, the next
diagnostic should be the unmodified stock `full_sweep` block alone, to
separate a merge problem from a sweep/base-cluster/bench activation
problem. Do not reflash either merged candidate as a working modification.

### Stock FullSweep control test

The unmodified 380-byte hayperek FullSweep block was then flashed at EEPROM
`0x4F6` (header `F4 16 60 01 00 AE`, no LED-off record). Its 380-byte
read-back matched. It also failed: no full sweep ran, with no speedometer
twitch. The verified simple-fix EEPROM was restored once more and its full
2048-byte read-back matched; the user confirmed normal behavior again
(immobilizer LED off, coolant warning blinking).

Conclusion: a **stock, publicly published FullSweep block does not activate
on this bench cluster either**. Therefore the merged-candidate failures do
not establish that our merge record is at fault; the sweep activation
problem exists independently. The merge remains statically valid but both
merged candidates are unverified. Further sweep work needs a cluster/bench
state in which the stock block actually runs.
