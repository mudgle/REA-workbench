# A real definition for your ECU — generated from your own binary

**ECU:** 4B0907551G · HW 0261206380 · SW 1037350241 · ME7.1 · 2.7T (APB) · 169 kW
**Method:** ran `me7info` v0.1.1 (the open-source tool that generates every pack on files.s4wiki.com) on your
`97D7.Original` read.
**Result:** **301 calibration maps located, 74 named maps written** — a working TunerPro definition for your
exact software, not a port from another part number.

Files: [`definition/4B0907551G-350241-tuner.xdf`](C:/REA/me71/definition/4B0907551G-350241-tuner.xdf)
(open this one), plus the full XDF, the JSON model, the `.ecu` logging file and your original bin.

---

## 1. What the tool did

```
$ me7info generate -x 4B0907551G-350241-tuner.xdf --full-xdf ... --model ... 4B0907551G-350241.bin
5120: stock scaling fits (PUE raw 17920 fits stock 700 mbar; PUMN raw 8960 stock 350 mbar, doubled 700)
301 calibration maps located from interpolation calls
1 measurement stubs not written; add needle_hex on the measurement
wrote 4B0907551G-350241.json / .xdf / .ecu
```

It worked from the C166 interpolation calls in your own code (`CALLS` + `MOV R12,#lo` / `MOV R13,#page`), so
the addresses are correct by construction for this binary rather than matched from another car.

## 2. Coverage

74 named maps across the functions that matter for tuning:

| Area | Maps in the definition |
|---|---|
| Ignition | **KFZW, KFZW2, KFZWOP, KFZWOP2, KFZWWLNM, FZWWLRLN, WFRL, KFNW, KFNWWL** |
| Torque structure | **KFMIOP, KFMIRL, KFMI_UM, KFMPED_UM, KFMDZOF_UM, KFMRES, KFMRESK, KFMLDMX** |
| Boost / LDR | **KFLDRL, LDRXN, LDRXNZK, KFLDRAPP, KFLDHBN, KFLDIMX, KFLDRQ2, LDRQ0DY, LDRQ1DY, LDRQ1ST, LDORXN, LDPBN, KFVPLGU** |
| Lambda / fuelling | **LAMFA, KFLAMKR, KFLAMKRL, KFLBTS_0_A, FKKVS, TVUB, KFVPDKLD/SD/SE** |
| Air / MAF | **MLHFM (512 pt), KFKHFM, KFMSNWDK, KFPRG, KFPBRK, KFPBRKNW, KFURL** |
| Idle / speed | **NLLM, NFSM, NLL2M, KFNLLNST, NASNOTKL, WDKUGDN** |
| Temperature / protection | **KFFWTBR, FWFTBRTA, KFFWL, KFLAFWL, KFTSRL, TLDIAPN, KIFZGHG** |
| Diagnostics / config | **ESKONF, DLBTS, DLAMTANS, KFBSTABGM** |

A full list is in the JSON/CSV the tool wrote. Note it does **not** include some non-tuner maps
(`KFPED`, `KFPEDR`, `KFDLULS` — those are in your file at `0x12E36`, `0x12FEA`, `0x19793`, confirmed
earlier), because the tuner subset only keeps maps filed under a tuner category.

## 3. Validation I ran on the output

| Check | Result |
|---|---|
| Tables decoding into their declared physical range and smooth | **68 / 74** clean |
| Cross-check against the 17 maps I had verified by content matching from the S4 pack | **14 / 14 present agree exactly** — KFLDRL `0x1D332`, LDRXN `0x1D878`, LDRXNZK `0x1D8BA`, KFTARX `0x1D756`, KFLDRAPP `0x1970E`, LDORXN `0x196E4`, LDPBN `0x196EC`, KFTSRL `0x1A2E9`, KFFWTBR `0x18832`, DWKRMSN `0x19473`, LDRQ1ST `0x1D51E`, KFFLLDE `0x1D5D6`, KFLDRQ2 `0x1D472`, KFLDHBN `0x196A4`. (The other 3 are not tuner maps, see above.) |
| Same definition regenerated on the Stage1 file | **74 / 74 identical addresses** — the tune moved no maps, so one definition serves both files |
| Values read from the Stage1 through this definition | KFLDRL row 0 ends `95.0 → 96.9 %`; LDRXN `104 → 151.6 %`, peak `130.3 → 180.9 %` — the boost changes exactly as reported |

**Two dimension glitches I fixed** (off-by-one curve length, a known ambiguity when a curve's axis starts at 0):

| Map | Generated | Fixed |
|---|---|---|
| LDRXN | 1×15, axis @0x1D85A | **1×16**, axis @0x1D858 (16 points, 1000–6700 rpm) |
| LDRXNZK | 1×17, axis @0x1D898 | **1×16**, axis @0x1D89A |

Both corrected versions read the full curve `104.0 … 130.3 %`. Everything else is untouched from the tool.

**Three tables still flagged for a manual look** (they decode, but their shape is odd — check before editing):

| Map | Address | Why |
|---|---|---|
| `KIFZGHG` | `0x1509A` | 1×8 declared 16-bit, values jump to 65300 — likely an 8-bit table |
| `KFMI_UM` | `0x14098` | 1×8, only values 9…14 (probably a scalar pair, not a curve) |
| `KFLDRQ2` | `0x1D472` | 8×4, values 0…500 (0.05 %/100 hPa) — plausible, just not smooth by my metric |

## 4. How to use it

1. TunerPro RT → **Open Definition** → `4B0907551G-350241-tuner.xdf`.
2. **Open Bin** → your `97D7.Original` (base offset 0, region 1 048 576 bytes — already in the XDF).
3. Edit. The definition is for **your** software: addresses are exact, no relocation, no guessing.
4. **Re-seal checksums** before flashing — TunerPro with the ME7Sum `ME7VAG` plug-in, or `me7sum in.bin out.bin`.
5. Keep the untouched original as master backup.

The `.ecu` file is a bonus: it turns `me7logger` into a logger for your car (measurement addresses for this
exact binary), so you can log boost actual vs. specified, lambda, ignition retard and EGT after flashing.

## 5. What this changes about the earlier reports

* The **partial 17-map XDF** I built earlier is now obsolete — use this one. It was correct, but the
  generated definition is complete and exact.
* The **Stage1 identification stands and is confirmed**: KFLDRL (duty ceiling 95 → ~99.8 %), LDRXN and
  LDRXNZK (load target 130 % → 181 %), with no ignition/fuel/torque-structure changes in the diff.
* The **S4 and A6 T/S packs** remain useful only as cross-references; you no longer need them for editing.

## 6. Provenance

* Tool: `me7info.exe` v0.1.1, [nyetlabs/me7-logger](https://github.com/nyetlabs/me7-logger) (GPLv3),
  Windows amd64 release, run locally with the embedded `config/` signature set.
* Input: your `…_97D7.Original` (MD5 `2a4202b8f8bc2b7ae70210460c79f2af`).
* Output: `4B0907551G-350241.json` model → the XDFs, `.ecu`, and (optionally) a full-map CSV.
* Nothing was written to any ECU; no binary was modified.
