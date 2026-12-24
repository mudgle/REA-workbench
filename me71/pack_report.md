# The `me71.zip` pack — do the XDFs fit your A6, and what I could salvage

**Pack:** `C:\Users\redacted\Downloads\me71.zip` · **Reviewed:** 2026-12-07
**Short answer:** the two XDFs are for a **different ECU** (8D0907551L, S4/A4 2.7T) and do **not** fit your
4B0907551G (A6 2.7T). They cannot be used on your file as they are. I ported the part that can be *proved* to
the A6 layout — **17 maps** — into a working partial definition:
[`4B0907551G_partial.xdf`](C:/REA/me71/4B0907551G_partial.xdf).
Along the way the S4 definition gave me the reference I was missing, and it finally identifies the two
biggest changes in your Stage1 file: **KFLDRL** and **LDRXN** (§5). That changes the assessment in the first
report — this is a real boost tune, not just a limiter nudge.

---

## 1. What is in the pack

| File | Size | Identity | Verdict |
|---|---|---|---|
| `551L Bosch.bin` | 1,048,576 | 8D0907551L / HW 0261207004 / SW 1037354145 | 8D0 (S4/A6 allroad 2.7T) — **not your ECU** |
| `551L Bosch (1).bin` | 1,048,576 | identical MD5 `963f5f95…` | duplicate of the above |
| `8D0907551L.bin` | 1,048,576 | same HW/SW, MD5 `146d346e…` | the same ECU, **stock** calibration |
| `Nefmoto stage1.xdf` | 15,301 | 6 tables, addresses 0x11C72 / 0x11D32 / 0x1C38E / 0x1DCF4 / 0x1E4C0 | classic **8D0** S4 stage-1 definition |
| `8D0907551L-0001-20261203/…-tuner.xdf` | 265,028 | 110 tables + 86 constants, `xdfkit-subset` | generated **8D0** definition (the good one) |
| `8D0907551L-0001-20261203/…-tuner.csv`, `.json`, `.kp`, `.meta.json` | — | the same model in other formats | supporting data |
| The four A6 files, `me7.1.zip` | — | unchanged from the first review | your car's data |

The generated package is a **me7-logger / xdfkit "tuner pack"** — the same family of definition that the
tool publishes per image. It is a genuinely good definition: 110 maps with Bosch names, descriptions,
categories, units and conversions. It is just built for `8D0907551L-0001`, not for your part number.

### 1.1 The 8D0 pair is a stock + "big MAF" tune

`8D0907551L.bin` and `551L Bosch.bin` differ in only 1,247 bytes, and the differences are exactly what a
MAF-housing change looks like:

| Region | Size | Map | What changed |
|---|---|---|---|
| `0x14254`–`0x14658` | 1,028 B | **MLHFM** (MAF linearisation, 512 points) | fully re-scaled: bottom 0 → 142.7 kg/h, top 1213 → **1407 kg/h** |
| `0x10CA1`–`0x10D65` | 196 B | **KFKHFM** (MAF correction map, 14×14) | re-shaped to match |
| `0x1FC1A`, `0x1FDBA`, `0xFFFE0` | 30 B | checksum table + main pair | re-sealed |

Both files verify: **64 of 64 block checksums OK, main pair `v + ~v = 0xFFFFFFFF`**. So the variant with the
rescaled MAF is properly sealed — it is a deliberate tune, not a corrupted read. Keep them if you ever work
on an 8D0 car; they are useless for the A6.

---

## 2. Why the XDFs do not fit your car

| | your ECU | the pack's ECU |
|---|---|---|
| Part number | **4B0907551G** (A6 C5) | **8D0907551L** (S4/A4 B5) |
| Hardware | **0261206380** | **0261207004** |
| Software | **1037350241** | **1037354145** |
| Code layout | X22k6 | different |
| Byte-identical content | — | 48.9 % of the 1 MB differs between the two images |

Concretely, reading the pack's XDF addresses out of *your* file gives nonsense:

```
KFZW   (ignition)  0x11C72  ->  your file reads 60.0, 75.0, 93.8, 112.5 °  (impossible)
KFMIOP (torque)    0x16186  ->  23.5, 1.2, 2.4, 9.8, 0.5, 0.0 %             (noise)
KFMIRL             0x14BEE  ->  156.6, 90.2, 0.6, 18.0, 1020.6 %           (noise)
```

The A6 and S4 calibrations are laid out at **different addresses with piecewise shifts** — the same Bosch
maps, moved. Measured shifts (8D0 offset → A6 offset) are not global: `+0x5A`, `+0x171`, `+0x172`, `+0x18B`,
`+0x47C`, `+0x2FFE`, and larger jumps in the 0x10xxx–0x14xxx area. That is why an unmodified XDF cannot
"just work", and why flashing the 8D0 binary into your ECU would be a mismatch of hardware **and** software.

**Do not** flash `551L Bosch.bin` / `8D0907551L.bin` into your A6, and **do not** open your A6 bin with the
8D0 XDF and start editing — every map you touch would land on the wrong data.

---

## 3. What I made work

I relocated the definition by content: for each map in the 8D0 catalogue, read its data from the S4 image,
then find the same data in your A6 image (exact byte match where the calibration is identical, shape match
plus physical-range/axis validation where it is not).

**Result: 17 maps ported, all validated** — the decoded physical values fall in the ranges the Bosch
definition declares, and the axes are real (monotonic rpm/duty/IAT grids, not noise).

| Map | A6 offset | Dims | Width | Conversion | Range in your file | Confidence |
|---|---|---|---|---|---|---|
| **KFLDRL** | `0x1D332` | 16×10 | 16 bit | 0.005 · X % | 0.0 … 95.0 % | high (97 % shape match, axes match) |
| **LDRXN** | `0x1D878` | 1×16 | 16 bit | 0.023438 · X % | 104.0 … 130.3 % | high (axis @0x1D858, exactly 0x20 before) |
| **LDRXNZK** | `0x1D8BA` | 1×16 | 16 bit | 0.023438 · X % | 104.0 … 130.3 % | high (knock variant, gap 0x42, axis @0x1D89A) |
| KFTARX | `0x1D756` | 8×8 | 16 bit | 0.000031 · X | 0.83 … 1.32 | medium (91 %) |
| KFLDRQ2 | `0x1D472` | 8×4 | 16 bit | 0.05 · X %/100hPa | 0 … 25 | medium (96 %) |
| KFFLLDE | `0x1D5D6` | 8×8 | 16 bit | 0.000031 · X | 0.67 … 1.02 | high (99.4 %) |
| KFPED | `0x12E36` | 16×12 | 16 bit | 0.003052 · X % | 0 … 100 % | high (axes match) |
| KFDLULS | `0x19793` | 8×8 | 8 bit | 5 · X hPa | 250 … 1000 hPa | certain (byte-identical) |
| KFLDHBN | `0x196A4` | 8×8 | 8 bit | 0.015625 · X | 1.7 … 3.0 | certain (byte-identical) |
| KFLDRAPP | `0x1970E` | 8×8 | 8 bit | 0.390625 · X % | 0 … 98.8 % | certain (byte-identical) |
| LDORXN | `0x196E4` | 1×8 | 8 bit | 0.75 · X % | 90 … 114.75 % | certain (byte-identical) |
| LDPBN | `0x196EC` | 1×8 | 8 bit | 10 · X hPa | 1350 … 1550 hPa | certain (byte-identical) |
| KFTSRL | `0x1A2E9` | 9×10 | 8 bit | 0.1 · X ms | 1.4 … 3.0 ms | certain (byte-identical) |
| KFPEDR | `0x12FEA` | 16×8 | 16 bit | 0.003052 · X % | 0 … 100 % | certain (byte-identical) |
| KFFWTBR | `0x18832` | 10×8 | 8 bit | 0.003906 · X | 0.02 … 0.35 | certain (byte-identical) |
| DWKRMSN | `0x19473` | 1×16 | 8 bit | −0.75 · X ° | −3.75 … −1.5 ° | certain (byte-identical) |
| LDRQ1ST | `0x1D51E` | 1×16 | 16 bit | 0.05 · X %/100hPa | 0.3 … 0.5 | certain (byte-identical) |

The full list with evidence and Bosch descriptions is in
[`4B0907551G_ported_maps.csv`](C:/REA/me71/4B0907551G_ported_maps.csv).

### 3.1 What is **not** ported

* **93 of the 110 maps** could not be located with confidence — including the ones most tuners want:
  KFZW/KFZW2 (ignition), KFMIOP/KFMIRL (torque structure), KFZWOP, KFMSNWDK, MLHFM, KFKHFM, KFFWL…
  Their calibrations genuinely differ between the two engines, so content matching cannot pin them.
* **All 86/102 scalars (constants)** — single-byte values cannot be relocated by content at all.
* Some axis addresses (the ones TunerPro needs for pretty labels); wherever the axis bytes were unique in
  your image the correct address **is** included, otherwise the axis is left as an ordinal index.

### 3.2 How to use it

1. TunerPro RT → *Open Definition* → `4B0907551G_partial.xdf`.
2. *Open Bin* → your `…97D7.Original` (or the Stage1 file). Base offset already 0, region 0x100000.
3. Edit **only** the 17 tables that appear — everything is address-verified against your binary.
4. **Re-seal the checksums** after any edit (TunerPro with the ME7Sum `ME7VAG` plug-in, or `me7sum in out`).
   An edited but unsealed ME7 image will not start.
5. Keep the original untouched as your master backup.

This is a *partial* definition, not a replacement for a proper 4B0907551G / X22k6 DAMOS or XDF. Treat the
"medium" rows as verified-but-worth-a-second-look, and never add a table to it by guessing an address.

---

## 4. Method (so you can re-run or extend it)

1. Parsed both XDFs (TunerPro XML): 110 tables for the tuner pack, 6 for the Nefmoto file, with cell
   address, width, dimensions, axis addresses, conversions and declared min/max.
2. Confirmed which binary each XDF belongs to: the XDF addresses decode to sensible Bosch values in
   `8D0907551L.bin` / `551L Bosch.bin` and to noise in the A6 file.
3. Built a **piecewise offset map** between the two images from long common byte runs and from 94 axis arrays
   that appear verbatim in both.
4. For every catalogue map, tested each candidate shift, scored the fit (RMS error / value range), then
   validated the winner against the definition's own physical range and its axis monotonicity.
5. Emitted a new XDF containing only the tables that passed, with the source descriptions kept and the A6
   address noted in each description.

---

## 5. Bonus: this identifies your Stage1's biggest changes

The S4 definition gave a reference for maps that are absent from the A6 file's own layout, and two of the
Stage1 areas matched them unambiguously:

| Stage1 area | Offset | Was | Now identified as | Change |
|---|---|---|---|---|
| **D** | `0x1D340` (inside `0x1D332`) | "16×10 limiter block, 19 000" | **KFLDRL** — boost pressure control linearisation (wastegate duty cycle) | ceiling **95 % → 96.9 / 98.8 / 99.8 %**, mid-range cells +0.3…+8 % |
| **F** | `0x1D878` | "16-point curve ×1.388" | **LDRXN** — maximum specified load (the boost target) | **104→151 %, peak 130 → 181 % load** (+38.8 %) |
| **G** | `0x1D8BA` | "second copy ×1.388" | **LDRXNZK** — same map *during continuous knock* | same scaling, three cells slightly different |
| **E** | `0x1D656` | "8×8 Q15, corner +3 %" | an unnamed 8×8 Q15 LDR/torque factor map, byte-identical to 8D0 offset `0x1DAD2` | corner 1.000 → 1.030; other cells −2/−3 counts |

The F/G pairing is the clincher for the naming: in the S4 definition LDRXN sits at `0x1DCF4` and LDRXNZK at
`0x1DD36` — exactly **0x42 bytes apart**, and the two A6 curves are at `0x1D878` and `0x1D8BA`, also exactly
0x42 apart, each with its own 16-point rpm axis 0x20 bytes in front. That is a layout fingerprint, not a
coincidence.

**This corrects the first report.** Areas D/F/G are not anonymous limiters: they are the two maps that
actually govern boost. Raising LDRXN from a 130 % load target to 181 % and opening the KFLDRL duty ceiling
from 95 % to ~100 % is a **substantial boost increase**, not a marginal limiter nudge. Areas A, B, C and I
remain unidentified, but the functional centre of gravity of this file is now clear: it is a
**boost-target / boost-duty Stage 1**.

What that means in practice:

* Expect noticeably more boost than stock, especially mid-range — this is the part of the file that "does"
  something.
* The LDRXNZK edit matters: the boosted load target is now held **even while the ECU is retarding for
  knock** — the difference between "more boost in theory" and "more boost on 95 octane in July".
* Nothing else was raised to match: no ignition, no fuel/lambda, no torque-structure (KFMIOP/KFMIRL) and no
  component-protection changes are in the diff. On a 2.7T that combination is exactly where you get either
  a torque-limiter fight (the ECU pulls back what the boost map asks for) or, if the limiters cooperate,
  real load with stock-level timing and lambda headroom.
* The K03 turbos are the mechanical limit. Log boost actual vs. specified, EGT and knock retard on the first
  drives; if specified boost is far above actual, the ECU is already limiting and the tune is mostly
  cosmetic; if actual follows specified, watch EGT and knock closely.

---

## 6. Files produced

| File | Contents |
|---|---|
| [`4B0907551G_partial.xdf`](C:/REA/me71/4B0907551G_partial.xdf) | 17-map TunerPro definition for your A6 file |
| [`4B0907551G_ported_maps.csv`](C:/REA/me71/4B0907551G_ported_maps.csv) | the same list with evidence and physical ranges |
| [`report.md`](C:/REA/me71/report.md) | the original in-depth file/tune analysis (see the §5 correction above) |
| [`stage1_word_changes.csv`](C:/REA/me71/stage1_word_changes.csv), [`stage1_curves.png`](C:/REA/me71/stage1_curves.png) | per-word diff and plots from the first review |

**References:** [me7-logger / me7info](https://github.com/nyetlabs/me7-logger) (the tool family this XDF pack
comes from), [ME7Sum](https://github.com/nyetlabs/ME7Sum) (checksum re-sealing and verification),
[s4wiki ME7 tuning](https://s4wiki.com/wiki/Tuning) (map names and conversions).
