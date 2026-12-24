# Vane sweep — CK 038906019CK / 360763

## Hook

N75 duty is written by the LDR (boost control) task at file `0x21174` (CPU `0xA1174`):

```
A1170  E6F408E9  MOV  R4,#0E908H      ; N75 output register
A1174  8404BECC  MOV  [R4],0CCBEH     ; value from N75 duty map path
```

Signature across EDC15P dumps:

```
E6 F4 08 E9 84 04 BE CC     (file 0x21170; hook is +4)
```

Found in 49 of 774 dumps in the working collection, all at file 0x21170.

The value `0xCCBE` is the output of the ROM map lookup called with the N75 map
pair selected at `0xA0BEA` (pointer slots `0x1250/0x1252`; the DAMOS names
`ldwTVoekKF` / `ldwTVspoKF`). `0xE908` is therefore the N75 duty output register.

## Stub

- Assembled with openc166; 174 bytes at file `0x11B00` (CPU `0x91B00`).
- Hook bytes at `0x21174`: `DA 09 00 1B` (`CALLS 9,0x1B00`).
- Conditions: idle (CAN rpm raw 0x640..0x12C0), pedal <= 1 raw, speed <= 30 raw.
- Sweep: 20.00 % .. 85.00 % N75 duty (raw 0x07D0..0x2134), 1 % steps, divisor 7
  LDR calls per step; state in free RAM 0xC82A..0xC82E.
- When not idle it writes the original value from `0xCCBE`.
- Default is continuous while conditions hold; one-cycle and cruise-switch
  options are not implemented in this build.

## Verified

- `ck_vane.bin`: DEV013 reseal, 7 blocks, `bad: []`.
- Stub logic simulated in openc166 (DPP3=3, CS4 RAM): active -> 0x07D0 written,
  progression 0x07D0 -> 0x0834 -> 0x0898 after 8 calls; inactive -> 0xCCBE
  pass-through.

Not tested on a running engine.
