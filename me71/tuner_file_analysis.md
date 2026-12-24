# The tuner's Stage 1 file — what it is, and whether it's the one to use

**File:** `1796672848_me7.1-autosta_luettu_Stage1.bin` (MD5 `d4fbc104169a1fed0c887e632a365a01`)
**Identity:** 4B0907551G · HW 0261206380 · SW 1037350241 · EPK `42/1/ME7.1/5/6010.01//X22k6/Dstb1g/270599/`
**Checksums:** **ME7Check v1.12 — "No errors found. File is OK."**
**Size of the work:** **2,387 bytes changed across 39 regions** (the file you were given before had 358).

This is a completely different class of file from the one we started with. It is a **full calibration** —
ignition, torque model, lambda, boost limits, monitoring and axes — not a boost-only nudge.

---

## 1. What it changes

| Group | Maps | Bytes | What it does |
|---|---|---|---|
| **Boost demand** | LDRXN, LDRXNZK | 64 | — see §2, this is the headline |
| **Boost limits** | KFLDHBN, KFLDRAPP, KFVPDKLD, LDORXN, LDPBN, NDLDRAPU | 437 | altitude / overboost / application limits re-shaped for the higher boost |
| **Wastegate** | *KFLDRL unchanged* | 0 | stock duty linearisation — see §2 |
| **Torque model** | KFMIOP, KFMIRL | 658 | top of KFMIOP raised **90 → 99 %**; inverse map reshaped |
| **Ignition** | KFZW, KFZW2, KFZWOP, KFZWOP2, KFZWWLNM | ~1,050 | the high-load columns completely re-timed (see §3) |
| **Ignition axis** | SNM16OPUW | 68 | rpm axis rescaled (11 000→12 000 … 26 000→28 000) |
| **Lambda** | LAMFA, KFLBTS_0_A | 246 | driver lambda **0.91** at high load; component protection **enriched** (0.77→0.74 etc.) |
| **Monitoring** | KFMDZOF_UM, KFMPED_UM | 192 | allowable-torque tolerance raised |
| **Knock** | KRFKLN, DWKRMSN | 78 | knock-control offsets adjusted |
| **Cam timing** | KFNW, KFNWWL | 36 | VVT maps touched |
| **MAF diagnosis** | KFMLDMX | 320 | threshold set to **6553 kg/h (max)** — see §4 |
| **ID block** | ECUID table | 25 | **VAG sw number 0001 → 0002** |
| **Checksums** | block table + main pair | 85 | re-sealed correctly |

---

## 2. Boost: the "no limit" strategy

```
LDRXN      1000  1240  1520  1760  2000  2240  2520  3000  3520  4000  4520  5000  5350  5800  6100  6700 rpm
stock      104   120   128   130   129   129   126   124   125   124   125   126   126   120   113   107 %
tuner      203   220   244   270   290   300   305   307   307   307   303   298   293   285   274   264 %
```

**307 % load** — that is not a boost target, that is "remove the load limit". The tuner left **KFLDRL stock**
(duty linearisation, 95 % ceiling), so the boost PID will simply drive duty to the top of the stock map and
the turbo makes whatever it can, with knock, lambda and EGT protection as the only ceiling.

That is a legitimate strategy (common on ME7), but it means **boost is limited by the hardware, not by a
calibrated target** — so the 270 hp / 450 Nm claim depends entirely on the turbo's condition and the fuel.

---

## 3. Ignition: this is where the power comes from — and the risk

At 4 000–6 500 rpm, comparing the columns the engine actually reaches (120.8 % and 144.8 % load) and the
off-map ones:

```
load →        120.8 %        144.8 %        168 %         191 %
stock         12.8°          6.0°          −1.5°         −10.5°
tuner         21.0°          18.0°          19.5°          19.5°     (4000 rpm row)
stock          9.8°          6.0°          −2.2°          −9.0°
tuner         26.3°          21.0°          21.0°          21.0°     (5000 rpm row)
```

So: **+8…+16° in the reachable range, +21…+30° in the cells stock never used.** The tuner effectively
re-calibrated the whole high-load timing surface instead of leaving Bosch's safety placeholders — exactly
the work I said the first file was missing, done aggressively.

On a healthy stock 2.7T with **98 RON** and a good intercooler, 18–21° at 1 bar is plausible. On 95 RON, in
summer heat, it will rely on knock control constantly. That is the single thing to log.

---

## 4. Red flags worth knowing about

| Item | What it is | How serious |
|---|---|---|
| **KFMLDMX = 6553 kg/h** | MAF plausibility/over-range diagnostic threshold set to maximum | **Masks a real fault path** (P0103-class). Common on big-MAF conversions; on a stock MAF it is a diagnostic defeat — if the MAF fails, the ECU won't catch it the way it should. |
| **VAG sw number 0001 → 0002** | ID block rewritten | Cosmetic/version marker, but it means the file no longer reports the OEM software version. |
| **LDRXN 307 %** | No load limit | Fine if the hardware is healthy; no margin if the wastegate sticks. |
| **KFMIOP 99 %** | Torque model ceiling raised to the maximum | Needed for the power, but it also removes the model's built-in headroom. |
| Timing above 168 % load | +21…+30° vs stock | Those cells are only reachable if the turbo actually makes ~1.6 bar — on K03s they sit unused. |

---

## 5. How the three files compare

| | Stock | First vendor file | **This tuner file** | My conservative build |
|---|---|---|---|---|
| Bytes changed | — | 358 | **2,387** | 358 + 178 |
| Boost demand | 130 % | 181 % | **307 % (no limit)** | 155 % |
| Duty ceiling | 95 % | 99.8 % | stock 95 % | 97.5 % |
| Timing at 145 % load | 6° | **6° (untouched)** | **18–21°** | 4.5° |
| Lambda at load | stock | stock | **0.91 + enriched protection** | stock + knock enrichment |
| Torque model | 90 % | 90 % | **99 %** | 92.7 % |
| Expected | 230 hp / 310 Nm | boost reached, flat | **≈ the 270 hp / 450 Nm claim is credible** | ~250 hp / ~370 Nm |

---

## 6. Verdict

**This is a real stage 1 — the one the chart describes.** It does the ignition, fuel, torque-model and
monitoring work that the first file skipped, the checksums are correct, and the lambda protection was made
*richer*, not leaner. If it is what is currently in the car and the car pulls cleanly, you are running a
genuine tune.

Three things I would still do:

1. **Log it**: knock retard per cylinder, lambda actual, boost actual, EGT, on 98 RON, in warm weather. If
   retard is persistent at 4 000–6 000 rpm, it is running on the knock sensor rather than on calibration.
2. **Know what the MAF threshold change means**: with KFMLDMX maxed, a failing MAF will not be caught by the
   over-range diagnostic. If the car ever runs oddly, suspect the MAF early.
3. **Match fuel to the file**: this calibration assumes high-octane. On 95 RON I would not use it as-is.

**Compared with what I built:** the tuner file is the one that makes the claimed power; my conservative
candidate is the safe fallback if this one proves too aggressive on your fuel. Both are checksum-clean and
both can live on the same laptop — log the tuner file first, and only fall back if the logs say you must.

Nothing was modified in this file; it was only read, verified and attributed.
