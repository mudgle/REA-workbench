# EDC16C31 5,000-series v2 — final file matched to the supplied O_09VAC3 reference

## Final v2 file

- **File:** [bmw_bosch_edc16c31_hardcut_popcorn_5000_v2_flames.bin](bmw_bosch_edc16c31_hardcut_popcorn_5000_v2_flames.bin)
- **Size:** 2,097,152 bytes
- **SHA-256:** `5989695f868e33590e9e66f5b28232a0d999d1b4ef0e79cd6bb4c1dd7bfeda6c`
- **Checksum at `0xFFBF8`:** `0x89565437` — verified
- **Source reference:** `C:\Users\redacted\Downloads\1037361891_O_09VAC3.bin`
- **Reference SHA-256:** `e93069882a08b5d4a1286740eb7c1cc9f830b5d06e8a91bf4c98e28496b5b2c4`

The final v2 is the supplied reference **byte-for-byte**, with only the four-byte
embedded EDC16 additive calibration checksum corrected:

- Stored checksum in the reference: `0xF430C2B4` — stale; did not validate.
- Recomputed checksum in the final file: **`0x89565437`** — validates.
- Only offsets `0xFFBF8–0xFFBFB` differ from the supplied reference.

This supersedes every earlier 5,000 rpm v2 copy I produced. The v1 fuel-cut-only
file and both 4,250 rpm files were left unchanged.

## What the supplied JSON definitions confirmed

The EdcMasterHP JSON definitions resolve the map orientation unambiguously:

- For **Nm→IQ (JSON name “IQ to Nm Conversion”)** at `0xEA5EE`, `0xEAAD2`,
  `0xEAD16`:
  - **AxisX = Torque**, stored at `map-32`, factor 0.1 Nm.
  - **AxisY = RPM**, stored at `map-64`, factor 1 RPM.
  - In the reference, AxisY ends **`5000, 5001, 5005`**.
  - At AxisY index 14 (**5001 rpm**), the reference values are
    `[0, 150, 7000, 7000, 7000, 7000, 7000, 7000, 7000, 7000, 7000, 7000, 7000, 7000, 7000, 7000]`.
    The last 14 torque columns are all **7000 raw = 70.00 mg/stroke**; the first
    two retain 0 and 150.
  - At AxisY index 15 (**5005 rpm**), all 16 columns are zero.
  - AxisY index 13 is **5000 rpm**. AxisX in the reference reads
    `[0,200,400,600,800,1100,1400,1700,2000,2500,3000,3500,4000,4500,4999,5000]`
    raw torque = 0–500.0 Nm; this is retained exactly from your reference.
- For **SOI** at `0xECD2C`, `0xECF70`, `0xED1B4`, `0xEEC5E`:
  - **AxisX = IQ**, stored at `map-32`, factor 0.01 (raw 0–7500 = 0–75.00).
  - **AxisY = RPM**, stored at `map-64`.
  - The reference AxisY ends **`4250, 5000, 5001`** in all four maps.
  - The last four SOI values in the reference are in its final row:
    first two columns stay `1150, 1193` (the original row values), and columns
    2–15 become **64382 unsigned = −1154 signed**, about −27° using the JSON
    0.023412 deg/count factor (or −27.05° using 0.0234375).
  - All other SOI rows are otherwise as supplied.

The reference also contains edits beyond the three Nm→IQ maps, and these are
retained because the final v2 matches the reference exactly:

- Four **Lambda calculations** maps (`0xE91B0`, `0xE93F4`, `0xE9890`, `0xE9AD4`):
  AxisY becomes `…,4250,5000,5001`, and the last row is all `500` (0.500 V at
  factor 0.001).
- Five **N75** maps (`0xF7AAC`, `0xF7E7C`, `0xF80C0`, `0xF868C`, `0xF88D2`):
  AxisY ends at 5000/5001, and the final row's last 13 columns are `500`
  (5.00% at factor 0.01); the first three values stay map-specific.
- The earlier torque-limiter and SVRL edits already present in the base file
  that your reference was made from are retained.

## Important reachability caveat

The supplied reference still has **SVRL = 5000 rpm** and all five torque
limiters reaching **0 raw at 5000 rpm**. Therefore its 5001 and 5005 Nm→IQ
rows—and the new −27° SOI row at 5001—sit **after the effective fuel/torque
cut** in the current file. They are present exactly as requested/referenced,
but the ECU would not normally schedule fuel at those rows unless the cut
ceiling were also raised.

I did **not** re-apply my earlier, unrequested SVRL-5005/torque-plateau-5004
changes, because they are not in the file you supplied as the intended result.
If you want those rows reachable, that is a separate explicit change to SVRL and
the torque limiters.

## Other files left unchanged

These still verify and were not edited in this finalization:

- 4,250 v1: SHA-256 `9ce95462d7893602c88b3c06cbb2b86df4730f471e9f8d5be21ba53d696387a4`
- 4,250 v2: SHA-256 `51317d2b601c89b853aecdcde52de4d66a2d6107cefb275dc74eb2a37847f10d`
- 5,000 v1 fuel-cut-only: SHA-256 `436ea9f0c7bdc8116a03c5c92f152d17958bb13a03e78dadd670f4a19676b3cc`

## Reproduction

[finalize_edc16c31_reference_v2.py](finalize_edc16c31_reference_v2.py) verifies
the reference hash, writes the byte-identical image with recalculated checksum,
and verifies the output SHA-256.
Audit output: [hardcut_5000_reference_report.json](hardcut_5000_reference_report.json).

The supplied reference is a **sparse calibration-map container**, like the
original: the rest of the 2 MiB is erased `0xFF` plus a small metadata/checksum
area. Only static map and embedded EDC16 checksum validation is possible here;
live ECU/flash-tool validation, bench testing and monitoring remain required.
The late SOI/fuel rows are experimental and off-road-only; extreme late
injection carries serious turbo, exhaust-valve, catalyst/DPF and fire risk.
