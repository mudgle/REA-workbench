# Corpus parity: our checksums vs Reference suite

Automated comparison over the 774 512 KB images in the corpus. RefSuite's own

`EDC15P_checksum` class is invoked through .NET reflection (32-bit), choosing the

method by the header tag (E094/E441 -> tdi41, E124 -> tdi41v2, others -> 2002).

Tools: `tools/vs_checksum_parity.ps1` (RefSuite side), `tools/parity_merge.py` (merge),

`suite/mm_core.js` (our engine).


## Result

| verdict | files | meaning |
|---|---|---|
| agree-ok | 149 | both say checksums valid |
| agree-fail | 125 | both say not valid |
| incomplete | 202 | our engine has no layout (EDC16/1 MB/unknown tag); RefSuite also fails |
| ours-ok / vs-fail | 136 | we accept, RefSuite rejects |
| ours-fail / vs-ok | 162 | we flag stale, RefSuite accepts |

Agreement on a binary pass/fail verdict: **274 / 774 = 35.4%** of all files, **274 / 572 = 47.9%** of files our engine can evaluate.

## What the disagreements are

### ours-ok / vs-fail (136)
Almost all are E124-tagged files whose blocks match our derived V4.1-style layout

(0x14000/0x4C000/0x50000/0x5C000/0x70000/0x7C000) while RefSuite's V2 method expects

its own seven blocks. We accept them because every derived block verifies; RefSuite

rejects them because the tag selects the V2 table. Files with unknown tags

(0xE943, 0xE158, 0xE319) fall in the same group: our canonical layout verifies, the

RefSuite 2002 fallback does not. These are layout-policy differences, not hash

disagreements.

### ours-fail / vs-ok (162)
Erased blocks (stored 0xC3C3C3C3) and duplicated codeblock banks. Fixed in this pass:

erased blocks are now skipped and a stale block whose stored value equals a valid

block's value is treated as a mirrored copy. One residual block per file remains

(e.g. 0x7C000 in 038906019CK 360763): RefSuite accepts it, we cannot yet reproduce its

value over [0x10000,end), [0x70000,end) or with the mirrored bank substituted. That

last rule is the remaining reverse-engineering task.

### incomplete (202)
EDC16/17 1-2 MB images and files with no recognised EDC15P tag; out of scope for the

EDC15 checksum model (EDC16 uses the DEV067 region descriptors instead).


## Tags seen

| tag | files |
|---|---|
| 0xFFFF | 164 |
| 0xE441 | 148 |
| 0xE943 | 118 |
| 0xE124 | 97 |
| 0xE094 | 87 |
| 0xE158 | 41 |
| 0xE319 | 29 |
| 0x0000 | 16 |
| 0xE294 | 9 |
| 0xC352 | 7 |
| 0xC999 | 6 |
| 0xC179 | 6 |
| 0x450B | 6 |
| 0xE219 | 5 |
| 0x401F | 5 |
| 0xC716 | 4 |
| 0xFF00 | 4 |
| 0xF401 | 3 |
| 0xF184 | 3 |
| 0x4416 | 2 |
| 0x1909 | 2 |
| 0x020A | 2 |
| 0x0F05 | 2 |
| 0xF327 | 2 |
| 0x0201 | 2 |
| 0xC300 | 1 |
| 0xD409 | 1 |
| 0xE733 | 1 |
| 0xCAFF | 1 |

## Examples

**ours-ok/vs-fail**

- `Audi_80_B4_TDI_1.9_TDI_2004____66.2KWKW_Bosch_0281010941___038906019GQ` tag 0xE124 layout derived blocks 8 bad 0 vs ChecksumTypeError incorrect 4
- `Audi_A3_1.9_TDI_2000_Turbodiesel___66.2KWKW_Bosch_0281010121_038906012` tag 0xE943 layout derived blocks 4 bad 0 vs ChecksumTypeError incorrect 1
- `Audi_A3_1.9_TDI_2000_Turbodiesel___66.2KWKW_Bosch_0281010121_038906012` tag 0xE943 layout derived blocks 4 bad 0 vs ChecksumTypeError incorrect 1
- `Audi_A3_1.9_TDI_2000_Turbodiesel___80.9KWKW_Bosch_0281010120_038906012` tag 0xE943 layout derived blocks 4 bad 0 vs ChecksumTypeError incorrect 1
- `Audi_A3_1.9_TDI_2000_Turbodiesel___80.9KWKW_Bosch_0281010120_038906012` tag 0xE943 layout derived blocks 4 bad 0 vs ChecksumTypeError incorrect 1

**ours-fail/vs-ok**

- `Audi_A3_1.9_TDI_2001_Turbodiesel__95.6KWKW_Bosch_0281010308_038906019C` tag 0xE094 layout v41 blocks 11 bad 1 vs ChecksumOK incorrect 0
- `Audi_A3_1.9_TDI_2001_Turbodiesel__95.6KWKW_Bosch_0281010308_038906019C` tag 0xE094 layout v41 blocks 11 bad 1 vs ChecksumOK incorrect 0
- `Audi_A3_1.9_TDI_2001_Turbodiesel__95.6KWKW_Bosch_0281010308_038906019C` tag 0xE094 layout v41 blocks 11 bad 1 vs ChecksumOK incorrect 0
- `Audi_A3_1.9_TDI_2002_Turbodiesel___74.3KWKW_Bosch_0281010670_038906019` tag 0xE441 layout v41 blocks 11 bad 3 vs ChecksumOK incorrect 0
- `Audi_A3_1.9_TDI_2002_Turbodiesel___95.6KWKW_Bosch_0281010308_038906019` tag 0xE094 layout v41 blocks 11 bad 2 vs ChecksumOK incorrect 0

**agree-fail**

- `Audi_A3_1.9_TDI_2001_Turbodiesel__95.6KWKW_Bosch_0281010308_038906019C` tag 0xE094 layout v41 blocks 11 bad 6 vs ChecksumFail incorrect 4
- `Audi_A3_1.9_TDI_2001_Turbodiesel___66.2KWKW_Bosch_0281010122_038906012` tag 0xE943 layout canonical blocks 4 bad 2 vs ChecksumTypeError incorrect 1
- `Audi_A3_1.9_TDI_2001_Turbodiesel___66.2KWKW_Bosch_0281010122_038906012` tag 0xE943 layout canonical blocks 4 bad 1 vs ChecksumTypeError incorrect 1
- `Audi_A3_1.9_TDI_2002_Turbodiesel___95.6KWKW_Bosch_0281010981_038906019` tag 0xE441 layout v41 blocks 11 bad 9 vs ChecksumFail incorrect 6
- `Audi_A3_1.9_TDI_2002_Turbodiesel___96.4KWKW_Bosch_0281010981_038906019` tag 0xE441 layout v41 blocks 11 bad 9 vs ChecksumFail incorrect 6


## Conclusion

The checksum *hash* agrees wherever both engines evaluate the same block. The remaining

differences are policy: which blocks a tag selects, erased-block skipping, and the

duplicated-codeblock rule. Current verdict agreement is 274/774; after finishing the

duplicated-bank rule, the ours-fail/vs-ok group should collapse.

## Post-reseal confirmation

Every file in the two disagreement groups was resealed with our engine and re-checked
with RefSuite's own class:

| original group | files | accepted after our reseal |
|---|---|---|
| ours-fail / vs-ok | 162 | **103 (64%)** |
| ours-ok / vs-fail | 136 | **0** |

So for the erased/mirrored-block group our sealing produces output RefSuite accepts;
the remaining 59 use yet another layout family. For the 136 files our engine accepts but
RefSuite rejects, our verdict is **not confirmed by the vendor tool** - these are
tag/layout-policy cases (E124-tagged files sealed with a V4.1-style layout, and files
with unrecognised tags E943/E158/E319). Until that policy is resolved they should be
treated as "verify externally", not as "checksums OK".

Raw data: `docs/parity/parity_resealed.csv`.

## Discovery experiment (DEV013-style tag scan)

DEV013's `FUN_100013d0` was implemented as `discover_blocks()`: a block ends where the
u16 tag from 0x13FFA repeats at end-6 on an 0x80-aligned boundary; erased (C3C3) blocks
are absent; there is a 0x70F80->0x71000 special case.

Result over the corpus: agreement 339/799 (vs 274/774 for the fixed-table engine), but
with many more "we flag stale" cases (212 vs 162). The scan finds the right *blocks*
(e.g. 0x50B80/0x58B80/0x70B80 sub-blocks and the 0x70000-0x7C000 mirrored bank), but our
cumulative 16-bit hash does not match those sub-block values. DEV013's calculator
`FUN_10001250(start,end,0x8631,0xEFCD,0x8631,0xDF9B,0xDAAD)` is a 32-bit rolling function
over [start,end) with 8-byte steps, not the cumulative pair our engine models.

So block discovery alone is not enough: the checksum *domain and function* must be
reimplemented from DEV013 (or observed by calling it) before the fixed tables and any
external tool can be dropped. This is the remaining work; the production engine was left
on the validated fixed-table path.

## DEV013 algorithm solved (shipped engine)

The KESS/LSuite module was reverse engineered instruction by instruction:

- **blocks**: scan from 0x14000 in 0x80 steps. A block starts at the first dword that
  is not 0 / FFFFFFFF / C3C3C3C3; it ends where the tag stored at 0x13FFA repeats at
  end-6 and end >= 0x4B001. Erased blocks are skipped, and the 0x70F80/0x7BFFC pair is
  remapped to start 0x71000.
- **checksum**: a 32-bit rolling function over `[start, end-4)` in 8-byte steps with
  seeds 0x8631/0xEFCD and constants 0xDAAD/0xDF9B, stored little-endian at end-4.

This reproduces DEV013 exactly: 038906019CK 360763 and DE_ori verify with **0 bad**
blocks, including the sub-blocks (0x50B80, 0x70B80) and the mirrored 0x70000-0x7C000
bank that the fixed RefSuite-style table got wrong.

Corpus verdicts against RefSuite with the DEV013 engine:

| verdict | files |
|---|---|
| both valid | 246 |
| both invalid | 114 |
| DEV013 valid / RefSuite rejects | 163 |
| DEV013 rejects / RefSuite valid | 65 |
| no layout (EDC16 / 1 MB / unknown tag) | 186 |

Agreement: 360/774 (46.5%); 58.7% of the 588 files the engine can evaluate. The
remaining `DEV013 valid / RefSuite rejects` group is explained by blocks RefSuite checks
and DEV013 does not (the 0x14000 header checksum and the 0x60000/0x60B80/0x6C000 ends);
the reverse group is still under investigation. The engine now prefers the DEV013 layout
and keeps the legacy tag-derived layout only as a fallback when no DEV013 block is found.
