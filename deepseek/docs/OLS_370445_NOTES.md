# ExternalMapEditor project EDC15P_370445_038906019LJ_0281011222.ols - findings

This is far more useful than the PDF: it is a **ExternalMapEditor project with the full
Bosch symbol list** for SW 370445 / 038906019LJ / 0281011222, including the
English map names, the Bosch labels (mrw...), conversion factors and the file
addresses. The original 512 KB binary is embedded in the project at `0xC41788`
and matches `dump/Audi_A4_..._370445_4690.Original` byte-for-byte.

## Format (enough to parse)

- Header: length-prefixed `ExternalMapEditor File`.
- Each symbol: length-prefixed name, flags, length-prefixed Bosch label,
  conversion block (unit string + double factor/offset), then address pairs.
- For maps the pair is `[dataStart][dataEnd]` in file offsets (e.g. Idle RPM
  `mrwSTNABKL` -> `0x4D670..0x4D678`).
- Scalars are two bytes: `[start][start+2]`.
- 3203 labels were found; repeated per codeblock (bank 1 at 0x5xxxx, bank 2 at
  0x6xxxx, bank 3 at 0x7xxxx; block 0 copies at 0x4xxxx).

## Launch control maps (new - not in our catalogue)

| label | name | block 1 | block 2 | block 3 |
|---|---|---|---|---|
| mrwADB_KF  | Launch Control (torque limiter) | 0x4C682 | 0x5C682 | 0x6C682 |
| mrwADB2_KL | Launch Control 2 (torque limiter) | (same layout) | | |

`mrwADB_KF` is 4 cells (2x2), all `0x2710` (10000) in the factory file; the
axes are engine speed and vehicle/engine speed ratio. This is the factory
launch-limiter map the new RefSuite and the OLS both refer to.

## Idle governor (LLR) parameter block

`mrwLLR_*` parameters are **contiguous 16-bit values** in each codeblock:

```
0x521CC (block 1) / 0x621CC (block 2) / 0x721CC (block 3)
```

Values in the factory file (block 1/2):

```
0x521CC: 0x0370 (880)   idle setpoint, stationary warm
0x521CE: 0x04B0 (1200)  idle setpoint, driving / second source
0x521D0: 0x0000
0x521D2: 0xEA60 (60000)
0x521D4: 0x0005 (5)     mrwLLR_ANH  ramp up   [rpm/step]
0x521D6: 0x000A (10)    mrwLLR_ABS  ramp down [rpm/step]
0x521D8: 0x03E8 (1000)
0x521DA: 0x000C (12)
0x521DC: 0x0190 (400)   mrwLLR_UBR  speed threshold braking
0x521DE: 0x0032 (50)
0x521E0: 0x0884 (2180)  mrwLLR_AUS  upper rpm limit for idle control
0x521E2: 0x0FA0 (4000)
```

Block 3 differs (0x03B1 = 945, ramp 3, 4500) - each codeblock carries its own
idle calibration, which is exactly what we need for a per-bank lope.

## What this enables

1. **Launch control as a map edit** - write the 2x2 `mrwADB_KF` (and
   `mrwADB2_KL`) maps in the chosen codeblock; no code patch needed for the
   factory limiter path.
2. **Single-codeblock ghost cam via the idle governor** - edit the LLR
   parameter block of one codeblock (ramp steps and/or the P/I gains from the
   state parameter sets) so that calibration hunts while the other banks stay
   stock. This is the calibration-only route the PG6 document describes.

## Next step

Finish the OLS parser (name/label/address/length + axis counts) and generate an
`.edcdef`-style JSON for this SW, then wire:

- a Launch card that edits `mrwADB_KF` per codeblock;
- a Lope card that edits the LLR block of one codeblock.

Both can be validated against the embedded binary before touching the app.
