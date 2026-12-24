# Stage 1 gap analysis — what your tune changed, what it didn't, and what it should

**File:** `…_D8BF.Stage1` vs `…_97D7.Original` · **ECU:** 4B0907551G / HW 0261206380 / SW 1037350241
**Basis:** the 74-map definition generated from your own binary ([`definition/`](C:/REA/me71/definition/)),
so every change below is attributed to a named Bosch map with real units.

---

## 1. What the tune actually changed — 5 maps

| Map | Bosch name | Cells changed | Before → after |
|---|---|---|---|
| **LDRXN** `0x1D878` | Maximum specified load | 16 / 16 | **104–130 % → 148–181 %** (peak 130.3 → 180.9, **+38.8 %**) |
| **LDRXNZK** `0x1D8BA` | Max specified load, continuous knock | 16 / 16 | same +38.8 %, three cells 173.4 % instead of 173.7 |
| **KFLDRL** `0x1D332` | Boost control linearisation (wastegate duty) | 44 / 160 | high-duty columns **77–95 % → 83–99.8 %**; mid-range +0.2…+1.2 % |
| **KFMIRL** `0x119AE` | Engine load desired (inverse torque → load) | 10 / 192 | max-torque column **208–226 % → 228–244 %** (+10 %) |
| **KFKHFM** `0x14F04` | MAF correction map | 21 / 196 | high-load rows **0.97–1.00 → 1.01–1.03** (+2…+4 %) |

Plus three blocks that are not named maps:

| Block | Bytes | What it looks like |
|---|---|---|
| `0x132D2` | 10 | five words near the KFMIOP block, +5…+10 % — probably an axis/limit, not identifiable |
| `0x1D656` | 120 | an unnamed 8×8 Q15 factor map (between KFFLLDE and KFTARX) — corner 1.000 → 1.030, others −2/−3 counts |
| `0x73C78` | 12 | six words in a 6-byte-record table in the `0x870000` page — checksum/descriptor class |

**Nothing else in the file was touched.** Of the 74 named maps, the other **69 are byte-identical to stock** —
including every ignition map, every lambda map, the torque-structure maps and all the monitoring maps.

---

## 2. The gap — what a stage 1 normally does that this file doesn't

| Function | Map(s) | State | Why it matters here |
|---|---|---|---|
| **Ignition** | KFZW `0x15E5A`, KFZW2 `0x15F1A`, KFZWOP/OP2 `0x1560E/0x156BE` | **stock** | A +39 % load target on stock timing = the knock control does the "tuning" for you: it retards until the knock limit, and the extra boost mostly turns into heat. No advance was added anywhere, and no retard was deliberately taken out of the boosted cells either — the file is neutral. |
| **Torque structure** | KFMIOP `0x1314E` (optimal torque) | **stock** | KFMIOP's load axis ends at **185 %** with ~90 % torque at the top. Your new 181 % target sits *just inside* the model, so the ECU can still compute a torque request — but there is no margin left, and the model was not re-shaped for the higher airflow. |
| **Lambda** | LAMFA `0x1C05C`, KFLBTS `0x1906C` | **stock** | No enrichment was added for the extra air. Component protection lambda is untouched — good for safety, but it means the ECU may pull power via protection rather than fuelling the boost you asked for. |
| **Monitoring / diagnostics** | KFMI_UM `0x14098`, KFMPED_UM, KFMDZOF_UM | **stock** | These define the "allowable torque" window for plausibility monitoring. Raise airflow/torque without them and you risk torque-monitor faults or limp behaviour. |
| **Overboost diagnosis** | KFDLULS `0x19793` (Δp threshold, 250–1000 hPa) | **stock** | With the duty ceiling opened to ~100 % and the load target up 39 %, a boost overshoot can trip P0234 before the target is even reached. |
| **Boost control authority** | KFLDRL | **changed, but to the limit** | 99.8 % duty leaves the PID no headroom above the requested boost: if it overshoots it can only wait. 97–98 % is the usual ceiling for a stage 1. |

### Verdict

The file is a **boost-only tune with an aggressive target**:

* direction is right (load target + duty + inverse-load map + MAF trim is exactly how you raise boost),
* execution is **incomplete** — the supporting maps that make the extra boost *safe and repeatable*
  (ignition, lambda, monitoring, diagnostics) are untouched,
* the headline number (**181 % load**, ~+39 %) is a **K04-class request on K03 turbos** with stock timing
  and stock fuelling.

It will probably start, idle and pull harder — and then the ECU will defend itself with knock retard,
lambda protection and possibly a torque-monitor or overboost fault. That is exactly the profile people
describe as "feels strong once, then heat-soaked and flat".

---

## 3. What I would change to complete it (worksheet)

Ordered by importance. Values are starting points, not gospel — the **must-log** column says what decides
whether the number stays.

| # | Map | Cells | From | To (proposal) | Why | Must log |
|---|---|---|---|---|---|---|
| 1 | **LDRXN / LDRXNZK** | all 16 | 130 % peak | **150–160 % peak** (or keep 181 only with K04s/downpipes) | 181 % is beyond what K03s can hold; you pay for it in heat, not power | boost actual vs specified at 3 000–6 000 rpm |
| 2 | **KFLDRL** | col 9 (duty ceiling) | 99.8 % | **97–98 %** | leave the PID authority to correct overshoot | duty cycle, boost error |
| 3 | **KFMIOP** | high-load cells (col 9–10), 4 000–6 000 rpm | ~88–90 % | **+3…5 %** | give the torque model room for the higher airflow | actual torque vs model (ME7.1 "mdind") |
| 4 | **KFMI_UM / KFMPED_UM** | all | stock | **+5 %** on the same cells | keep plausibility monitoring consistent with the raised model | no P1630/P1650-class faults |
| 5 | **KFZW / KFZW2** | high-load columns at 4 000–6 500 rpm | stock (4–18°) | **stock, or −1…−2°** on the cells that knock | never advance blind; if logs show zero retard you may add 1–2° | knock retard per cylinder, EGT |
| 6 | **LAMFA** | high-load columns | stock | **0.90 → 0.85** if it isn't already there | protect pistons/valves at 1.0 bar+ | lambda actual vs specified, EGT |
| 7 | **KFDLULS** | all | 250–1000 hPa | **+100 hPa** on the threshold | stop P0234 during spool transients | fault memory after a week |

**Do not touch:** KFLBTS (component protection), ESKONF, and anything in the `0x73C78` / checksum blocks.

### If you want the file itself completed

I can produce a candidate binary with items 1–4 and 7 applied, re-sealed with ME7Sum, and read it back
through the definition to prove every cell — but item 5 and 6 need your logs before they are worth doing,
and the whole thing should be flashed with a wideband/EGT on the car. Say the word and I'll build it.

---

## 4. How to sanity-check any tune with this definition

1. Open `4B0907551G-350241-tuner.xdf`, open the tune's bin.
2. The maps that matter for a stage 1, in order: **LDRXN, LDRXNZK, KFLDRL, KFMIRL, KFMIOP, KFZW, KFZW2,
   LAMFA, KFLBTS, KFMI_UM**.
3. A coherent stage 1 moves **most of them together**, in the same direction, by amounts that agree with
   each other. A file that moves only the boost demand is asking for air it hasn't paid for in fuel,
   timing or model headroom.
4. Re-seal checksums (ME7Sum / ME7VAG) after any edit — the block checksums are the easy part, the main
   word sum is the one people forget.

## 5. Caveats

* LAMFA at `0x1C05C` reads 1.0 everywhere in the definition — the locator may have picked the wrong table
  for that one; treat LAMFA's *address* as unverified even though "LAMFA was not changed" is certain from the
  byte diff.
* The `0x132D2` block and the unnamed `0x1D656` map are not identified. They are small; they do not change
  the verdict.
* Torque/load percentages are ME7 "rl" figures from the definition's own conversions, not measured
  manifold pressure. The +38.8 % figure is exact; the absolute boost it implies depends on the air model.
