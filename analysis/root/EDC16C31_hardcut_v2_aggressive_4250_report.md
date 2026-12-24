# BMW EDC16C31 v2 — corrected aggressive 4,250 rpm hardcut

## Correction notice

The first v2 SOI edit was **transposed**. EdcMasterHP shows the SOI table with
**RPM as rows** and **IQ as columns**; the first attempt treated the two axes the
other way round, altered the IQ-axis header values, and put negative timing in
mid-RPM rows. That file has been replaced. **Do not flash any older v2 copy.**

- Invalid former v2 SHA-256: `638b02f48529523846555ef20a29d4ecc8fe52cb90bba71435767c729e538872`
- **Corrected v2 SHA-256:** `51317d2b601c89b853aecdcde52de4d66a2d6107cefb275dc74eb2a37847f10d`
- **Corrected v2 checksum at `0xFFBF8`:** `0x41AA0E1C`
- Corrected v2 size: 2,097,152 bytes
- Corrected v2 changed bytes: **386**
- Original SHA-256: `3f43fdf63c7c0780ee5f3b1b771fab44e6cc8b8c8309abd6d8db7f097ebfcba8`

The v1 fuel-cut-only image at 4,250 rpm was never affected because it does not
change any SOI table. It remains SHA-256
`9ce95462d7893602c88b3c06cbb2b86df4730f471e9f8d5be21ba53d696387a4`.

![Corrected modeled v2 fuel command and SOI profile](hardcut_v2_4250_profile.png)

*Calibration-model lookup, not an ECU log.*

## Correct SOI orientation

Each of the four SOI maps (`0xECD2C`, `0xECF70`, `0xED1B4`, `0xEEC5E`) has:

- **RPM rows** stored at `map-64`:
  `500,700,800,1000,1250,1500,1750,2000,2250,2500,3000,3500,4000,4250,4500,5000`
- **IQ columns** stored at `map-32`:
  raw `0,500,1000,1500,2000,2500,3000,3500,4000,4500,5000,5500,6000,6500,7000,7500`
  (displayed at 0.01 per count as `0.00..75.00`; EdcMasterHP labels the header
  IQ in mm3/stroke, while the supplied conversion factor was 0.01).

Both axis arrays in the corrected v2 are **byte-for-byte stock**. No RPM
breakpoint was inserted or rescaled.

### Where the retard was applied

Only rows **RPM ≥ 4,250** were changed: RPM rows **4,250, 4,500 and 5,000**.
Rows below 4,250 rpm are stock. In those three rows, only the high-IQ columns
8–15 were changed; columns 0–7 remain stock:

| IQ column, raw | Displayed (×0.01) | New SOI |
|---:|---:|---:|
| 4,000 | 40.00 | −5.0° ATDC |
| 4,500 | 45.00 | −8.0° ATDC |
| 5,000 | 50.00 | −10.0° ATDC |
| 5,500 | 55.00 | −12.0° ATDC |
| 6,000 | 60.00 | −13.0° ATDC |
| 6,500 | 65.00 | −14.0° ATDC |
| 7,000 | 70.00 | −15.0° ATDC |
| 7,500 | 75.00 | −15.0° ATDC |

Stored signed values for cols 8–15:
`−213, −341, −427, −512, −555, −597, −640, −640`
(raw × 0.0234375°). Lower IQ columns keep the original positive timing.
This placement matches the screenshot convention: at/after the limiter, on the
right (high-IQ) side of the table.

The previous “retard before the cut” explanation was wrong. There is no
injection to delay once the torque/Nm→IQ wall reaches zero fuel; the useful
retard is in the last fueled points approaching the limit and on re-engagement
just below it. Setting the RPM-at/after-limiter rows is what pulls the ECU's
interpolated timing late as RPM rises into the limiter.

### Modeled v2 full-load SOI, corrected orientation

| RPM | Torque raw | IQ mg/stroke | SOI range, four maps |
|---:|---:|---:|---:|
| 4000 | 5400 | 80.0 | +22.99 to +24.82° BTDC, stock |
| 4100 | 5400 | 80.0 | +7.80 to +8.89° BTDC |
| 4150 | 5400 | 80.0 | +0.20 to +0.93° BTDC |
| 4200 | 5400 | 80.0 | −7.04 to −7.40° ATDC |
| 4230 | 5400 | 80.0 | −11.81 to −11.96° ATDC |
| 4240 | 5400 | 80.0 | −13.41 to −13.48° ATDC |
| 4248 | 5400 | 80.0 | about −14.69° ATDC |
| 4249 | 5400 | 80.0 | about −14.85° ATDC |
| 4249.2 | 4320 | 49.08 | about −9.53° ATDC |
| 4249.4 | 3240 | 20.73 | about +20.4 to +22.4° BTDC |
| 4250 | 0 | 0.0 | no injection |

At 80 mg the IQ lookup uses the top 75.00 column, i.e. the full −15° ATDC ramp
column. As the final sub-rpm taper reduces IQ below 50/40 mg, the low-IQ
columns—which were intentionally left stock—return toward positive timing.
That is why the modeled SOI line rises near the very end after fuel quantity
has already collapsed.

## Non-SOI v2 changes — retained from the original build

- SVRL `0xE8200` stays stock 5,250 rpm; the 4,250 rpm cut is made by torque and
  Nm→IQ.
- Five 21x1 torque limiters (`0xE7CA6`, `0xE8262`, stationary `0xE82B8`,
  `0xE830E`, `0xE838E`) hold **5400 raw = 540.0 Nm** through 4,249 rpm and read
  0 at 4,250 rpm. The stationary map is raised from 3,000 rpm onward.
- Three Nm→IQ maps (`0xEA5EE`, `0xEAAD2`, `0xEAD16`) end their RPM axis at
  **4248, 4249, 4250 rpm**; the preceding high-output rows remain and the
  4,250 rpm row is all zero. Modeled fuel is 80.0 mg/stroke at 4,249 rpm and
  zero at 4,250 rpm.
- Injection-duration `0xF53D2` and rail-pressure targets were left stock after
  checking that their axes cover the operating point. The SOI ceiling table
  `0xEEEC4` was also left stock; a −15° ATDC command is below its 23.9–25.5°
  BTDC ceiling.
- EDC16 additive checksum was resealed after the SOI fix; it verifies in the
  corrected file.

Changed-byte audit for the corrected v2:
- 35 torque-limiter axis bytes
- 54 torque-limiter value bytes
- 18 Nm→IQ axis bytes
- 85 Nm→IQ zero-row bytes
- **191 SOI high-IQ-row bytes**
- 3 checksum bytes
- **No SVRL change, no SOI-axis change, no other changes**

## Reproduction and limits

Reproduce with [apply_edc16c31_hardcut_v2.py](apply_edc16c31_hardcut_v2.py).
Machine-readable details, including the final row arrays and modeled points:
[hardcut_4250_v2_patch_report.json](hardcut_4250_v2_patch_report.json).

This is still an experimental off-road-only calibration. High-load −15° ATDC
near the limiter can overheat or destroy the turbo, exhaust valves, catalyst or
DPF, and exhaust flames are a fire hazard. No live-engine validation was
performed; the supplied sparse map container allows static map/checksum
validation only. Monitor EGT, boost, rail pressure, SOI and fault codes on a
bench/dyno and stop at the first abnormal reading.
