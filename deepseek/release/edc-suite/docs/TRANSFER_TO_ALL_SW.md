# Transferring OLS knowledge to every EDC15P SW

Short answer: **yes, and for the launch map it is already done.** The OLS gives
ground truth for one SW; Ghidra shows how the code addresses that calibration;
the resulting signature then locates the same map in the other binaries.

## 1. Ground truth from the OLS (SW 370445)

- `mrwADB_KF` "Launch Control (torque limiter)" at file `0x4C682` (block 1),
  `0x5C682` (block 2), `0x6C682` (block 3); 4 cells, all `0x2710` (100.00 mg),
  followed by the axis words `0x0700 0x0800 0x0900 0x0A00`.
- LLR idle block at `0x521CC` / `0x621CC` / `0x721CC`.

## 2. Code binding from Ghidra (C166, 370445)

The launch torque limiter reads the map directly by DPP+offset:

```
0x483EA: f2 fe 82 c6   mov  r14,0xc682
0x483EE: 00 ed         add  r14,r13        ; index by ratio
0x483F0: a8 2e         mov  r2,[r14]
```

with the map page selected by DPP (offset 0xC682 + page 0x33 = CPU 0xCC682 =
file 0x4C682). Another site at 0x483D2 uses `0xC684` for the Y side. So the OLS
address is not a guess: the code provably reads it.

## 3. Data signature transfer

The OLS map block is distinctive:

```
10 27 10 27 10 27 10 27  00 07 00 08 00 09 00 0A
```

Scanning all 235 non-BMW EDC15P 512 KB originals:

- **214 files contain it**, 454 sites (typically 2-3 codeblocks);
- the remaining 21 are the 18 hook-less early variants, 2 without the block,
  and the non-EDC15P files.

This is now implemented in the app: `findLaunchMap()` scans the signature and
the Tools card "Launch control map (factory)" edits the four cells of every
found block to the chosen IQ limit (mg), then re-seals. Tested on 038906019CK:
2 codeblocks, 8 cells, 30 mg -> raw 3000, checksums OK.

## 4. LLR / single-codeblock lope

The LLR block itself is not transferable by raw values: the exact sequence
`880, 1200, 0, 60000, 5, 10` matches only 18 of 235 files because each SW
calibrates its idle setpoints/ramps differently.

To transfer the lope, use the **code** instead of the values:

1. In Ghidra find the LLR accessor of 370445 (the code that reads the block at
   `0x521CC`; the idle setpoint is loaded and ramped around it).
2. Build a signature of that accessor with the DPP/offset wildcarded.
3. Scan each SW, read the offset, add the DPP page -> LLR block address.
4. Validate with the structural pattern (two setpoints ~800-1300, then 0,
   60000, two small ramp values).

This is the same method that worked for the launch map, just on the code side.

## Limits

- The launch map edit changes allowed launch IQ, not a speed-gated rpm hold.
- 21 files have no signature (listed above) - they keep the old behaviour.
- The `0.01` factor (10000 = 100 mg) comes from the OLS conversion for this map;
  confirm the first dyno/log run.

## Lope is now automatic (no OLS needed)

The LLR calibration is reached through a per-bank **offset table** in flash: a
run of 16-bit values (60-70 entries) in the 0x2000-0x2700 range, where entry 9
is the first P-gain block, 10 the I block, and so on in groups of five.

`findLLRs()` locates that table in all three codeblocks; `lopeTable()` scales
the P/I blocks of the chosen bank and leaves the others stock.

Corpus: **154 of 235** non-BMW EDC15P files carry the table; all 154 scale and
re-seal with 0 bad checksum blocks. Tested live in the app:

- 370445: 3 codeblocks, strong -> P 100 -> 250, checksums OK (10 blocks)
- 360763 (CK): 2 codeblocks, mild -> P 100 -> 150, checksums OK (7 blocks)

The remaining files use a different calibration layout (early variants); they
keep the manual/OLS path.

## Limits

- Scaling P/I is empirical: it changes how hard the idle governor reacts, it is
  not a guaranteed lope. Mild first, switch banks back if it stalls.
- Only the selected codeblock changes, so you can compare banks live.
- The whole feature is calibration-only and re-sealed; no code patch.
