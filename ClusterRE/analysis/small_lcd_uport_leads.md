# VWK503MH 00AE small-LCD U-port segment lead

The ROM dumps now give a concrete in-firmware LCD path that was not available
before. This is a lead/partial map, not yet proof of arbitrary digit control.

## CDC16xxF-E LCD/U-port register map (datasheet, 11.3/Table 27-30+)

In LCD mode each `UxSEG` register holds segment data for two U-port pins
(4 segment bits each); a write to `U1SEG10` (0x1F99) loads all segment
information of all universal ports in LCD mode into the display.

| Port | UxD | UxSEG10 | UxSEG32 | UxM10/UxM32 | UxSEG54 | UxM54 | UxSEG76 | UxM76 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| U1 | 1F98 | 1F99 | 1F9A | 1F9B (U1M30) | 1F9C | 1F9D | 1F9E | 1F9F |
| U3 | 1FAC | 1FAE | 1FB0 | 1FAF / 1FB1 | 1FB2 | 1FB3 | 1FB4 | 1FB5 |
| U4 | 1FB8 | 1FBA | 1FBC | 1FBB / 1FBD | 1FBE | 1FBF | 1FC0 | 1FC1 |
| U5 | 1FC4 | 1FC6 | 1FC8 | 1FC7 / 1FC9 | 1FCA | 1FCB | 1FCC | 1FCD |
| U6 | 1FD0 | 1FD2 | 1FD4 | 1FD3 / 1FD5 | 1FD6 | 1FD7 | 1FD8 | 1FD9 |
| U7 | 1FDC | 1FDE | 1FE0 | 1FDF / 1FE1 | (only 4 pins) | | | |

Datasheet notes `U1.0..U1.3` are backplane ports, so U1SEG10/U1SEG32 carry
no segment bits; U1SEG10 is the load trigger in LCD mode.

## Firmware locations that write the segment registers

Bank-2 CPU addresses (main ROM offset = 0xE000 + addr - 0x8000):

- `0xDAA8` (212 bytes): writes `U1SEG76` 1F9E, `U7SEG32` 1FE0, `U1SEG10`
  1F99, `U3SEG10` 1FAE, `U4SEG76` 1FC0, `U5SEG76` 1FCC, `U5SEG10` 1FC6,
  `U3SEG76` 1FB4. Called from `0x6989` (boot/init path) and `0xD8D4`.
- `0xDB7C` (next variant): same U-port SEG registers, called from `0xD8DE`.
- `0xD8C7`: wrapper `JSR D8F1; JSR D9E1; JSR D8FE`.
- `0xD8D1`: `JSR D9E1; JSR DAA8; JSR D95F`.
- `0xD8DB`: `JSR DA49; JSR DB7C; JSR D9A0`.
- `0xD8F1`: copies `0x5EAC -> U7D (1FDC)` and `0x5EAB -> U5D (1FC4)`.
- `0xD8FE`: configures H ports/steppers (1F80..., mode registers), not the
  LCD SEG data.
- `0xDAA8` writes `U1SEG10` with 0 only when bit 0 of `0x1611` is clear;
  this is the all-segment load trigger, not a digit value.
  It also sets segment patterns from bits in `0x1608`..`0x1613`, e.g.
  `0x1610 bit3 -> U1SEG76 = 0x46 or 0x00 and U7SEG32 = 0x02 or 0x00`,
  and `0x1610 bit3` chooses `0x46/0x00`; other status bits choose `0x26`,
  `0x62`, `0x66` etc. on `U5SEG10`, `U5SEG76`, `U4SEG76`.

## Interpretation

These routines are clearly writing the on-chip LCD segment registers, not
just the warning-lamp serial mask (that one is U1D bit-banged by `0x65D9`
from `C805`). `0xDAA8` being called from the boot path suggests the small
LCD's basic icon/segment state is set there.

What is still missing for full "arbitrary digits/segments" control:

- mapping of the bit patterns to the physical glass segments;
- whether a display RAM/frame buffer exists in RAM for the numeric digits
  (these routines load constants selected by status flags, not a full digit
  bitmap);
- the mid-run update function for clock/odometer digits.

The register map and `DAA8`/`DB7C` writers are the concrete next target for
bench confirmation (write a segment register via the custom RAM write and
watch the glass) or for further ROM disassembly.

## Follow-up: is the numeric odometer/clock display on these registers?

A full direct-reference scan of the main ROM finds:

- only `0xDAA8` and `0xDB7C` write `U1SEG10 = 0x1F99` (the all-segment load
  trigger); no indexed or indirect `U1SEG10` writer was found;
- the other `STA abs,X` results in the U-port range (`0x1F97`, `0x1FAB`,
  `0x1FB7`, `0x1FC3`, `0x1FCF`, `0x1FDB`, from `0xD9E1`/`0xDA49`) are the
  port tristate/mode registers, not the SEG data registers;
- all currently identified writes to `UxSEG` are the fixed status-selected
  constants in `0xDAA8`/`0xDB7C` and a handful of individual TSB/TRB edits
  (e.g. `0xEF91` writing `U1SEG54`).

So the U-port LCD driver appears to control a small set of fixed indicator
segments, not the numeric odometer/clock digit bitmap. No digit font/display
buffer for those numbers has been found in main-ROM code yet. The remaining
place to look is the separate display-controller path (the cluster also has
a separate LCD/NEC display subsystem); the numeric digit path is still open.

## NEC display-controller ROM status

The supplied dump includes only `NEC-LOWER-0x00000-0x0FFFF` (64 KiB). Its
contents are clearly display-controller data: ASCII strings include
`SERVICE`, `SERVIS`, `GURT ANLEGEN`, `FASTEN`, `SEATBELT`, the four
`TEST 1/4`..`TEST ENDE` strings and time/date strings. The kw1281test
`NecUpperBankDumper.cs` documentation describes this as a 128 KiB FIS
display controller with 20-bit CALL addresses, PRAM at `0xEE00-0xFCFF`,
and a separate upper 64 KiB (`0x10000-0x1FFFF`) that is not in the dump
set. The kw1281test command to get it is `DumpVdoNecRomHigh [FILENAME] [START]`.

Attempted `ReadSoftwareVersion` twice on COM4 at the end of round 10: the
controller did not wake up (bench asleep/off), so the upper ROM dump was
not obtained. Next step when the cluster is awake: run
`kw1281test COM4 10400 17 DumpVdoNecRomHigh `.build\vdo_nec_rom_high.bin`
and merge/review the full 128 KiB display ROM. Note this dumper is invasive
on the NEC (writes a PRAM stub and briefly redirects a display-task return
address) and is intended for a bench cluster only.

No Ghidra NEC 78K-family processor is installed (12.2 has V850 only), so a
processor module or a simple dump/table review would be needed to analyze
the NEC code itself.

### 78K0 module test (negative)

Installed the qwertymodo `ghidra-78k0` module and imported the lower NEC
ROM with it. Raw import auto-analysis found **0 functions / 0 instructions**;
seeding the reset vector `0x2926` and interrupt vectors manually produced
garbage 78K0 decoding (e.g. `ADD A,[HL+0xC1]`, `MOVW 0xff01,#0x2009`), only
16 instructions total. That is inconsistent with valid firmware. Together
with the dumper's `CALL` note (PC7-0, PC15-8, then PC19-16 high nibble), this
indicates the FIS controller is **78K0R-class 20-bit**, not the 16-bit
78K0. The qwertymodo module is the wrong family; do not rely on that
disassembly. No 78K0R Ghidra processor module was found in a quick search.
