# BMW EDC16C31 hard-cut / popcorn limiter — 4,250 rpm

## Deliverable

- **Modified calibration:** `bmw_bosch_edc16c31_hardcut_popcorn_4250.bin`
- **Size:** 2,097,152 bytes (0x200000)
- **SHA-256:** `9ce95462d7893602c88b3c06cbb2b86df4730f471e9f8d5be21ba53d696387a4`
- **Source SHA-256:** `3f43fdf63c7c0780ee5f3b1b771fab44e6cc8b8c8309abd6d8db7f097ebfcba8`
- **Scope:** fuel-cut hard limiter in all gears, including neutral
- **Cutoff:** 4,250 rpm

![Modeled in-gear fuel command before and after the hardcut](hardcut_curve_4250.png)

*Calibration-model lookup, not a live ECU log.*

The original file was only read. All edits are in a new output file.

## What was changed

This is the EDC16C31 **Nm→IQ hard-cut** method: the fuel conversion maps are
given a zero-output row at the cutoff, so the fuel request collapses in the
last RPM instead of following the stock soft torque taper. No SOI timing,
boost, rail-pressure, EGR, DPF, or power tables were changed. This is a fuel-cut
hardcut, not a timing-retard/pop-and-flames calibration.

| Map | Address / bytes | Original | Modified |
|---|---:|---|---|
| SVRL rev limit | `0xE8200` (2 B) | 5,250 rpm (`0x1482`) | **4,250 rpm (`0x109A`)** |
| Nm→IQ map 1 RPM row axis | `0xEA5E8..0xEA5ED` | 4500, 5000, 5500 rpm | **4248, 4249, 4250 rpm** |
| Nm→IQ map 1 final row | `0xEA7CE..0xEA7ED` | high fuel output | **all 16 cells = 0** |
| Nm→IQ map 2 RPM row axis | `0xEAACC..0xEAAD1` | 4500, 5000, 5500 rpm | **4248, 4249, 4250 rpm** |
| Nm→IQ map 2 final row | `0xEACB2..0xEACD1` | high fuel output | **all 16 cells = 0** |
| Nm→IQ map 3 RPM row axis | `0xEAD10..0xEAD15` | 4500, 5000, 5500 rpm | **4248, 4249, 4250 rpm** |
| Nm→IQ map 3 final row | `0xEAEF6..0xEAF15` | high fuel output | **all 16 cells = 0** |
| Stationary torque limiter | `0xE82B8` (21 cells) | soft taper from 3,000 rpm onward | high-RPM tail extended from normal limiter `0xE8262` |
| Stationary tail bytes | `0xE82CC..0xE82DF` | 3000, 2100, 1700, 1400, 1250, 790, 0 … 0 | **5400, 5400, 5400, 5400, 5400, 4850, 4170, 3560, 2700, 940, 0** |
| EDC16 calibration checksum | `0xFFBF8..0xFFBFB` | `0x21AA00DB` | **`0x0F5AB09D`** |

The RPM rows immediately before the cutoff (4,248 and 4,249 rpm) retain normal
fuel output. Above the 4,250 rpm row the ECU holds the last row, which is zero.
At full load, linear lookup of the edited maps gives about **75.9 mg/stroke at
4,249 rpm and 0 mg/stroke at 4,250 rpm** through all three Nm→IQ maps.

The neutral/stationary limiter at `0xE82B8` was extended because its original
tail falls from 790 to zero around 4,200–4,400 rpm and would otherwise prevent
the engine from cleanly reaching the new 4,250 rpm wall when revving freely.

## Verification

- **129 changed bytes in 11 contiguous runs.** Every changed offset is in one
  of the calib maps or the checksum field listed above; no other byte changed.
- All edited RPM axes are strictly increasing and end at 4,250 rpm.
- Rows at 4,250 rpm are all zero; the two preceding rows retain high output.
- The original passes its embedded EDC16 additive checksum; the modified file
  also passes after resealing `0xFFBF8`.
- EDC16 checksum parameters: additive sum over big-endian 32-bit words from
  file offsets `0xDFF80..0xFFBF7`, constant `0x2FE01B00`, checksum stored big-endian
  at `0xFFBF8`; the two descriptor records begin at `0xE0078` and `0xE00A0`
  (magic markers at `0xE0080` and `0xE00A8`).
- The output is deterministic and can be reproduced with `apply_edc16c31_hardcut.py`.

The supplied file is a sparse calibration-map container: only ~125 KB of the
2 MB is populated and the rest is `0xFF`; LSuite reports it as *Partial data*
and cannot identify it as a full ECU dump. The embedded calibration checksum is
valid, but the unrelated 8-byte compatibility metadata at `0xFFB70`, a
full-ECU boot/flash checksum, or live ECU behaviour cannot be verified from
this container alone. Those bytes were left unchanged. Use a proper full
read/checksum-capable flashing workflow that validates both the calibration
and compatibility checks, and bench/diagnostic validation before flashing.

## Practical limits

A hard fuel cut at 4,250 rpm is a real mechanical shock to the engine, mounts,
clutch/dual-mass flywheel and exhaust/turbo. The stock file was not otherwise
tuned or verified for this feature. This is an off-road/competition-style
calibration; check local law and do not hold the limiter on a stock catalyst,
DPF or dual-mass flywheel. No live-engine validation was possible here.

## Reference background used for the method

- [ECUEdit: EDC16C31 hardcut discussion — torque-to-IQ approach](https://www.ecuedit.com/bmw-e46-330d-m57-hardcut-edc16c1-t29350)
- [MHH AUTO: EDC16C31 hardcut — stationary limiter must be extended](https://mhhauto.com/printthread.php?tid=296745)
- [Tuners Guild: diesel hardcut vs petrol pop/flame calibration](https://community.tunersguild.com/t/audi-a4-b7-3-0tdi-bkn-2005-popcorn-flame/240/3)
