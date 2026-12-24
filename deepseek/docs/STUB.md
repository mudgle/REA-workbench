# The 676-byte multimap stub — byte spec

Extracted byte-exactly from the bench-tested `038906019KC / 1037366500` image at
file offset **0x1A000** (CPU 0x9A000). Length **676 (0x2A4)** bytes. The blob is
stored in `src/edc15p_multimap.py` as `STUB_HEX`.

Properties:

* position independent — every branch is `JMPR`/`JB` relative, no absolute
  self-reference; it can be placed in any erased 2-byte-aligned flash region;
* exactly one absolute external call: `EE_WRITE` at stub+0x38;
* uses only fixed hardware SFRs (`0xFE00/02/04`, `0xFE0E`) and platform-fixed RAM
  addresses (see the table below), so the same bytes run on every tested SW once
  `EE_WRITE` is retargeted.

## Layout

| off | len | content | notes |
|---|---|---|---|
| 0x000 | 0x54 | init / pending-save / EE_WRITE block | see below |
| 0x054 | 0x04 | `F3 F2 26 C8` = `movb RL1,[0xC826]` | **VIN gate load** |
| 0x058 | 0x04 | `8A F1 7D 00` = `jb r1.0, +0x7D` | to 0x156 when bit0 set |
| 0x05C | 0xFA | 17 VIN comparisons + branch | **VIN lock** (XOR 0xDA constants) |
| 0x156 | 0x14E | map select → input edge detect → gauge → save → replay/RETS | |

### Init / save block (0x000-0x053)

```
0x000  E6 F1 FF FF    mov  r1,#0xFFFF
0x004  42 F1 24 C8    cmp  r1,0xC824      ; virgin-ECU flag
0x008  3D 05          jmpr cc_NE,0x014
0x00A  E0 01          mov  r1,#0
0x00C  F6 F1 24 C8    mov  0xC824,r1
0x010  F6 F1 26 C8    mov  0xC826,r1
0x014  E0 01          mov  r1,#0
0x016  42 F1 24 C8    cmp  r1,0xC824      ; pending map number?
0x01A  2D 1C          jmpr cc_EQ,0x054     ; -> skip EEPROM save
0x01C  EC F0 … EC F6  push r0,r2,r3,r5,r6
0x026  E6 F3 00 80    mov  r3,#0x8000
0x02A  E6 07 08 00    mov  0xFE0E,#8       ; EE mode
0x02E  F2 F1 24 C8    mov  r1,0xC824
0x032  F0 51          mov  r5,r1           ; value
0x034  E6 F2 20 00    mov  r2,#0x20         ; EEPROM byte 0x20
0x038  DA 09 6A 03    calls 0x9036A        ; --- EE_WRITE (patch point) ---
0x03C  06 F2 00 C8    add  r2,#0xC800
0x040  B9 A2          movb [r2],RL5        ; mirror 0xC820 = value
0x042  E0 01          mov  r1,#0
0x044  F6 F1 24 C8    mov  0xC824,r1
0x048  FC F6 … FC F0  pop r6,r5,r3,r2,r0
0x052  00 7F          add  r7,r15
```

### Map select (0x18A)

```
0x18A  F3 F2 20 C8    movb RL1,[0xC820]    ; saved map 1/2/3
0x18E  49 21          cmpb RL1,#1   -> 0x19C: DPP 0x34/35/36
0x192  49 22          cmpb RL1,#2   -> 0x1AC: DPP 0x38/39/3A
0x196  49 23          cmpb RL1,#3   -> 0x1BA: DPP 0x3C/3D/3E
0x19A  0D DD          else -> 0x156 (keep the stock bank)
```

**RL1 is the stub selector, not the codeblock ID.** The codeblock ID value is
the variant: **1 = automatic, 2 = manual, 3 = 4x4**. On DF/KC6500 the selectors
land on: RL1=1 → DPP 0x34 (CB2 manual), RL1=2 → DPP 0x38 (CB3 4x4), RL1=3 →
DPP 0x3C (CB1 automatic). On CK360763 the same IDs sit in different slots, so
read the file's codeblock ID byte at its address ID. See
[CODEBLOCK_TYPES.md](CODEBLOCK_TYPES.md).

### Patch points used by the installer

| name | stub offset | original | replacement |
|---|---|---|---|
| EE_WRITE call | **0x038** (4 B) | `DA 09 6A 03` | `DA seg lo hi` of the target's EE_WRITE |
| VIN gate | **0x054** (4 B) | `F3 F2 26 C8` | `E7 F2 01 00` (`movb RL1,#1`) |
| VIN compare block | 0x05C-0x155 | 17 comparisons | zeroed (dead code) |
| no-persist | **0x01A** (1 B) | `2D` (`jmpr cc_EQ`) | `0D` (`jmpr cc_UC`, never save) |
| gauge off | **0x292** (2 B) | `F3 F2` (`movb RL1,[0xCB23]`) | `0D 05` (`jmpr cc_UC,0x29E`) |
| tacho rpm map 1 | **0x220** (2 B data) | `A0 0F` = 4000 | user value |
| tacho rpm map 2 | **0x22C** (2 B data) | `40 1F` = 8000 | user value |
| tacho rpm map 3 | **0x232** (2 B data) | `E0 2E` = 12000 | user value |

### Gauge on / off

The gauge override is chosen at 0x292: the mode counter `[0xCB23]` is compared to
1 and 2 and the code jumps to the IAT (0x26C) or boost (0x274) display value,
otherwise it falls through to the epilogue with the stock rpm value in `r4`.
Replacing the `movb` at 0x292 with `jmpr cc_UC, 0x29E` skips the whole dispatch:
the tacho always shows rpm, while the map-number flash (0x20E-0x236) and the map
switching still work. **C166 `JMPR` displacements count words, not bytes** — the
offset must be `(target - (addr + 2)) / 2`, hence `0D 05`, not `0D 0A`.

## Fixed RAM / SFR addresses used by the stub

| address | use |
|---|---|
| 0xC820 | EEPROM mirror byte 0x20 = active map (1/2/3) |
| 0xC824 | pending-save word (0xFFFF = virgin) |
| 0xC826 | bit0 = VIN verified / multimap enabled |
| 0xC940 | 17-byte VIN copy (only read by the removed lock) |
| 0xC36E | input byte, bit0 = clutch |
| 0xC374 | input byte, bit0 = cruise SET |
| 0xC377 | input byte, bit0 = cruise CANCEL |
| 0xC036 | intake-air-temperature value |
| 0xCB20 | SET edge latch |
| 0xCB21 | tacho flash countdown |
| 0xCB22 | CANCEL edge latch |
| 0xCB23 | gauge mode 0/1/2 |
| 0xFE00/02/04 | DPP0/1/2 (calibration banks) |
| 0xFE0E | boost ADC (also used by the EE write sequence) |

## Rebuilding the stub from the donor image

```python
stub = image[0x1A000:0x1A000 + 676]
```

`src/edc15p_multimap.py` does exactly this at build time (the constant was
generated from the donor, not hand-typed) and asserts the length.

## Encoded-SET variant (e.g. 038906019DF / 1037360018)

Some EDC15P software takes cruise SET as a byte value rather than a bit. In
1037360018 the stock code at `0x97062` reads `0xC377` and treats **`0x06` or
`0x08`** as the request; both branches set `0xC376 = 1`. The original stub's
`JNB R1.0` test can never match either value.

`MM.buildStub()` supports an optional `encodedSet` address:

- The map-step trigger branch at stub `0x15E` is redirected to a comparator at
  stub `0x66` in the (otherwise unused) VIN-gate block:
  `CMPB RL1,#6 / JMPR cc_Z,0x166 / CMPB RL1,#8 / JMPR cc_Z,0x166 / JMPR cc_UC,0x16E`.
- The gauge toggle at stub `0x238` reads the configured CANCEL address instead
  of `0xC377` (SET is no longer a bit).
- In this mode `triggerBits` is `[clutch, cancel]`; the map trigger address comes
  from `encodedSet`, and the gauge cancel address from `cancelAddress` or the
  second trigger bit.
- `MM.analyze()` reports `encoded`, `encodedSet`, `encodedClutch` and
  `encodedCancel` for an installed encoded-SET stub.

For 1037360018 the addresses used by the tool are clutch `0xC36E`, encoded SET
`0xC377` (`0x06`/`0x08`), and CANCEL `0xC379`.
