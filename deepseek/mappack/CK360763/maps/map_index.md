# CK 360763 — map index

All addresses are file offsets; CPU = file + 0x80000. The bank sections follow the CK-specific variant identity. `CK` = in the CK/VAGSuite detected 138-map list; `EXT` = structurally validated reference-extended map.

| Bank | Codeblock | Variant | Maps | Window | DPP0 |
|---|---|---|---|---|---|
| cb2_manual | 2 | manual | 250 | 0x6C000–0x7BFFF | 0x3C |
| cb3_4x4 | 3 | 4x4 | 250 | 0x4C000–0x5BFFF | 0x34 |

## Scale notation

`factor*raw+offset unit`; `raw` means no reliable scale was assigned and the raw word is the value.

## Codeblock 2 — 'manual' (CK catalogue label; active boot bank)

Physical window 0x6C000–0x7BFFF, body 0x70000, DPP0=0x3C. The codeblock number 2 is firmware-verified by the byte at file 0x71B62. The 'manual' variant is CK catalogue metadata, not firmware-verified; the populated banks are near-identical. Also labelled codeblock 1 / cb1 by the suite mm_core and reference mappack.

### Boost (22)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x71B96 | 0xF1B96 | CK-0081 | SVBL Boost limiter | 1×1 | 1*x+0 | 2 | CK / high |
| 0x71FAA | 0xF1FAA | CK-0083 | Boost correction by temperature | 10×16 | 1*x+0 Boost limit (mbar) | 0 | CK / high |
| 0x75F56 | 0xF5F56 | EXT-0255 | Map- Boost shutdown freezing time characteristic (ldwVZDZ_KL) | 1×8 | 0.0001*x+0 Factor | 0 | EXT / medium |
| 0x75F7A | 0xF5F7A | EXT-0249 | Boost shutdown freeze time curve (ldwVZAR_KL) | 1×8 | 0.01*x+0 Freeze time (s) | 0 | EXT / medium |
| 0x769FA | 0xF69FA | EXT-0231 | Boost correction by water temperature (ldwTW_KF) | 8×8 | 0.01*x+0 Limitation of Boost (in %) | 0 | EXT / medium |
| 0x76AA2 | 0xF6AA2 | EXT-0247 | Boost correction basic setpoint map (ldwTWGRDKF) | 8×8 | 1*x+0 Boost correction (mbar) | 0 | EXT / medium |
| 0x76B46 | 0xF6B46 | CK-0119 | PID map - I amplification (ldwIRfakKL) | 1×16 | 0.0001*x+0 Output PID value multiplication | 0 | CK / high |
| 0x76B76 | 0xF6B76 | EXT-0257 | Speed dependent - Boost actuator lower limit line (ldwGRminKL) | 1×6 | 0.01*x+0 Actuator treshold (%) | 0 | EXT / medium |
| 0x76BCE | 0xF6BCE | EXT-0239 | Boost actuator upper limit curve (ldwDRmaxKL) | 1×16 | 0.01*x+0 Actuator limit (%) | 0 | EXT / medium |
| 0x76C12 | 0xF6C12 | CK-0120 | PID map - D amplification (ldwDRfakKL) | 1×16 | 0.0001*x+0 Output PID value multiplication | 0 | CK / high |
| 0x76C56 | 0xF6C56 | CK-0121 | PID map - DT1 memory factor (ldwDR_gfKL) | 1×16 | 0.0001*x+0 Output PID value multiplication | 0 | CK / high |
| 0x76C7E | 0xF6C7E | EXT-0237 | Atmospheric pressure correction linearization map (ldwLDBdPKL) | 1×2 | 1*x+0 Atmospheric pressure (mBar) | 0 | EXT / medium |
| 0x76CBE | 0xF6CBE | CK-0122 | Boost target map | 10×16 | 1*x+0 Boost target (mbar) | 0 | CK / high |
| 0x76EDE | 0xF6EDE | EXT-0253 | IAT dependent - Injection correction (ldwTLUEKL) | 1×7 | 0.0001*x+0 Correction | 0 | EXT / medium |
| 0x76F10 | 0xF6F10 | CK-0123 | PID map - P amplification (ldwPRfakKL) | 1×16 | 0.0001*x+0 Output PID value multiplication | 0 | CK / high |
| 0x76F48 | 0xF6F48 | EXT-0233 | Boost pressure control OFF treshold line (ldwREG0WKL) | 1×10 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x76F74 | 0xF6F74 | EXT-0235 | Boost pressure control ON treshold line (ldwREG1KL) | 1×10 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x7717C | 0xF717C | EXT-0251 | IAT dependent - Boost correction (ldwTVTLKL) | 1×7 | 0.0001*x+0 Correction | 0 | EXT / medium |
| 0x771A2 | 0xF71A2 | EXT-0241 | Boost control - cold start shutdown water characteristic map (ldwKSTWKL) | 1×10 | 0.01*x+0 Boost switch-off time (s) | 0 | EXT / medium |
| 0x772B4 | 0xF72B4 | CK-0125 | Boost limit map | 10×10 | 1*x+0 Maximum boost pressure (mbar) | 0 | CK / high |
| 0x7849C | 0xF849C | EXT-0243 | Boost control - maximum positive deviation (ldwRMXpRKL) | 1×10 | 1*x+0 Maximum deviation (mbar) | 0 | EXT / medium |
| 0x784C8 | 0xF84C8 | EXT-0246 | Boost control -(fakemap probably) | 1×10 | 1*x+0 | 0 | EXT / medium |

### Climate (1)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x7800C | 0xF800C | EXT-0467 | AC Compressor water temperature switch-off limit line (klwWTab_KL) | 1×3 | 0.1*x+-273.1 Water temperature treshold (°C) | 0 | EXT / medium |

### Cooling (21)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x7761C | 0xF761C | EXT-0445 | Water temperature basic setpoint - cooler basic map (kuwGRD_KF) | 8×8 | 0.1*x+-273.1 Temprature setpoint for cylinder head (°C) | 0 | EXT / medium |
| 0x7776C | 0xF776C | EXT-0421 | Cooler setpoint correction map 2 (kmwKOR2_KF) | 8×8 | 0.1*x+-273.1 Output Temperature (°C) | 0 | EXT / medium |
| 0x777FA | 0xF77FA | EXT-0413 | Coolant setpoint - Heating requirement maximum selection curve (kmwKOR5_KL) | 1×5 | 0.1*x+-273.1 Set temperature (°C) | 0 | EXT / medium |
| 0x77812 | 0xF7812 | EXT-0417 | Coolant setpoint Oil temperature correction curve (kmwKOR3_KL) | 1×5 | 0.1*x+-273.1 Temperature correction (°C) | 0 | EXT / medium |
| 0x7782A | 0xF782A | EXT-0415 | Coolant setpoint - No climatronic correction characteristic map (kmwKOR4_KL) | 1×5 | 0.1*x+-273.1 Set Temperature (°C) | 0 | EXT / medium |
| 0x7785C | 0xF785C | EXT-0443 | Relative cooling requirement control map (kuwSTEU_KF) | 8×8 | 1*x+0 Desired cooling power (W) | 0 | EXT / medium |
| 0x77904 | 0xF7904 | EXT-0447 | Water temperature basic setpoint - target will map 1 (kuwSOLL1KF) | 8×8 | 0.1*x+-273.1 Load-dependent output Temperature (°C) | 0 | EXT / medium |
| 0x77A54 | 0xF7A54 | EXT-0441 | Radiator fan-caster correction map 2 (kuwNLKORK2) | 8×8 | 1*x+0 Correction (s) | 0 | EXT / medium |
| 0x77AFC | 0xF7AFC | EXT-0437 | Radiator after-run pump time (kuwNLGRDKF) | 8×8 | 0.02*x+0 Run time (s) | 0 | EXT / medium |
| 0x77C5E | 0xF7C5E | EXT-0431 | Hydraulic cooling fan basic speed map (kuwHyGRDKF) | 8×8 | 1*x+0 Fan speed (rpm) | 0 | EXT / medium |
| 0x77D06 | 0xF7D06 | EXT-0433 | Hydraulic fan speed normalization map (kuwHyLFTKF) | 8×8 | 1*x+0 Offset correction | 0 | EXT / medium |
| 0x77DAE | 0xF7DAE | EXT-0427 | Electric cooling fan basic speed map (kuwElGRDKF) | 8×8 | 1*x+0 Fan speed (rpm) | 0 | EXT / medium |
| 0x77E42 | 0xF7E42 | EXT-0429 | Electric fan speed characterization curve (kuwElLFTKL) | 1×8 | 0.01*x+0 Duty cycle (%) | 0 | EXT / medium |
| 0x77E86 | 0xF7E86 | EXT-0419 | Cooler refrigerant pressure characteristic line (kuwKVM_KL) | 1×6 | 1*x+0 Cooling capacity (W) | 0 | EXT / medium |
| 0x77EDA | 0xF7EDA | EXT-0423 | Cooling fan demand map | 6×6 | 1*x+0 Output demand (W) | 0 | EXT / medium |
| 0x77F4A | 0xF7F4A | EXT-0439 | Radiator fan-caster correction map (kuwNLKORKF) | 8×8 | 1*x+0 Correction (s) | 0 | EXT / medium |
| 0x77FDE | 0xF7FDE | EXT-0435 | Oil temperature correction line for overrun (kuwNLOELKL) | 1×8 | 0.02*x+0 Correction (s) | 0 | EXT / medium |
| 0x78134 | 0xF8134 | EXT-0425 | Cooling water heating characteristic map (khwKHTL_KL) | 1×10 | 0.1*x+-273.1 Temperature treshold (°C) | 0 | EXT / medium |
| 0x78180 | 0xF8180 | EXT-0453 | Speed dependent - Heating generator on treshold line (khwKH_ZUKL) | 1×6 | 0.01*x+0 Generator treshold (%) | 0 | EXT / medium |
| 0x781D4 | 0xF81D4 | EXT-0451 | Speed dependent - Heating generator off treshold line (khwKH_ABKL) | 1×6 | 0.01*x+0 Generator treshold (%) | 0 | EXT / medium |
| 0x78230 | 0xF8230 | EXT-0449 | Engine-off command delay time characteristic map (khwUTF_KL) | 1×10 | 0.1*x+0 Time to engine-off (s) | 0 | EXT / medium |

### Detected maps (18)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x6CD2A | 0xECD2A | EXT-0475 | Water temperature dependent load IQ increase | 6×10 | 0.01*x+0 IQ (mg/stroke) | 0 | EXT / medium |
| 0x6DD78 | 0xEDD78 | EXT-0479 | ARD Ramp rate load change - negative quantity trend | 5×8 | 0.15*x+0 mg/stroke per second | 0 | EXT / medium |
| 0x6DDEA | 0xEDDEA | EXT-0481 | ARD Ramp rate load change - positive quantity trend | 5×8 | 0.15*x+0 mg/stroke per second | 0 | EXT / medium |
| 0x6DF5A | 0xEDF5A | EXT-0491 | Load impact detection speed/gear map - Negative | 5×5 | 0.01*x+0 Injected Quantity (mg/stroke) | 0 | EXT / medium |
| 0x6E372 | 0xEE372 | EXT-0489 | Charged air overheat protection map | 3×3 | 0.0001*x+0 Correction factor | 0 | EXT / medium |
| 0x71B4A | 0xF1B4A | CK-0080 | MAP/MAF switch (0 = MAF, 257/0x101 = MAP) | 1×1 | 1*x+0 switch (raw) | 4 | CK / medium |
| 0x742E2 | 0xF42E2 | CK-0106 | BIP Basic characteristic line | 1×10 | 1*x+0 Time in microseconds | 0 | CK / high |
| 0x7442E | 0xF442E | CK-0108 | BIP temperature correction | 1×10 | 0.000244*x+0 Crankshaft ° | 0 | CK / high |
| 0x7517E | 0xF517E | CK-0116 | Fuel volume correction map | 8×9 | 0.002441*x+0 IQ correction per 100K | 0 | CK / high |
| 0x7545E | 0xF545E | EXT-0477 | Measurement Blocks 190-199 values | 11×10 | 1*x+-3840 Diagnostic Value Type (ID) (-3585 = Unused) | 0 | EXT / medium |
| 0x76424 | 0xF6424 | EXT-0493 | Parallel control engine altitude correction map | 4×10 | 0.01*x+0 Correction (%) | 0 | EXT / medium |
| 0x76630 | 0xF6630 | EXT-0495 | Parallel control engine temperature correction map | 5×8 | 0.01*x+0 Correction (%) | 0 | EXT / medium |
| 0x76716 | 0xF6716 | EXT-0486 | (fakemap) | 1×10 | 1*x+0 | 0 | EXT / medium |
| 0x76892 | 0xF6892 | EXT-0484 | (fakemap) | 1×10 | 1*x+0 | 0 | EXT / medium |
| 0x76FCA | 0xF6FCA | CK-0124 | N75 duty cycle | 13×16 | -0.01*x+100 Duty cycle % | 0 | CK / high |
| 0x77C04 | 0xF7C04 | EXT-0497 | Water critical temperature basic map | 5×5 | 0.1*x+-273.1 Critical temperature (°C) | 0 | EXT / medium |
| 0x783A2 | 0xF83A2 | EXT-0499 | Engine Oil soot level map | 7×5 | 1*x+0 Engine oil soot load index | 0 | EXT / medium |
| 0x7BA24 | 0xFBA24 | EXT-0487 | Advanced thrust characteristic map | 1×25 | 0.01*x+0 Temperature corrected taget quantity (mg/stroke) | 0 | EXT / medium |

### Diagnostics (17)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x730CC | 0xF30CC | CK-0084 | VCDS Diagnostic IQ Limit 1 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x730DC | 0xF30DC | CK-0086 | VCDS Diagnostic MAP Limit 1 | 1×1 | 1*x+0 | 0 | CK / high |
| 0x730E0 | 0xF30E0 | CK-0087 | VCDS Diagnostic MAP Limit 2 | 1×1 | 1*x+0 | 0 | CK / high |
| 0x730F8 | 0xF30F8 | CK-0088 | VCDS Diagnostic IQ Limit 2 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x73100 | 0xF3100 | CK-0089 | VCDS Diagnostic IQ Limit 3 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x73108 | 0xF3108 | CK-0090 | VCDS Diagnostic MAP Limit 3 | 1×1 | 1*x+0 | 0 | CK / high |
| 0x7312C | 0xF312C | CK-0092 | VCDS Diagnostic IQ Limit 4 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x73138 | 0xF3138 | CK-0093 | VCDS Diagnostic IQ Limit 5 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x7313C | 0xF313C | CK-0094 | VCDS Diagnostic IQ Limit 6 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x73150 | 0xF3150 | CK-0095 | VCDS Diagnostic IQ Limit 7 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x7317C | 0xF317C | CK-0096 | VCDS Diagnostic Torque Limit | 1×1 | 0.00390625*x+-0.203125 | 0 | CK / high |
| 0x73184 | 0xF3184 | CK-0097 | VCDS Diagnostic IQ Limit 8 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x7319C | 0xF319C | CK-0098 | VCDS Diagnostic IQ Limit 9 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x731A4 | 0xF31A4 | CK-0099 | VCDS Diagnostic IQ Limit 10 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x7346C | 0xF346C | CK-0100 | VCDS Diagnostic Torque Display offset | 1×1 | 1*x+0 | 0 | CK / high |
| 0x73484 | 0xF3484 | CK-0102 | VCDS Diagnostic MAP Display offset | 1×1 | 1*x+0 | 0 | CK / high |
| 0x734CC | 0xF34CC | CK-0103 | VCDS Diagnostic IQ Display offset | 1×1 | 1*x+0 | 0 | CK / high |

### EGR (20)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x6D96A | 0xED96A | EXT-0333 | Altitude dependent - EGR setpoint characteristic map (arwPSKORKL) | 1×6 | 0.1*x+0 Air quantity (mg/stroke) | 0 | EXT / medium |
| 0x75562 | 0xF5562 | EXT-0331 | Airmass backup values map (arwLMVGWKF) | 8×8 | 0.1*x+0 Airmass (mg/stroke) | 0 | EXT / medium |
| 0x75624 | 0xF5624 | CK-0118 | EGR 01 | 13×16 | 0.1*x+0 Mass Air Flow (mg/stroke) | 0 | CK / high |
| 0x7583A | 0xF583A | EXT-0343 | EGR Basic-Setpoint map (VP44) | 2×2 | 0.1*x+0 Target air quantity (mg/stroke air) | 0 | EXT / medium |
| 0x7584E | 0xF584E | EXT-0365 | Pressure - EGR Setpoint height correction (arwPAKORKL) | 1×4 | 0.1*x+0 mg/stroke air | 0 | EXT / medium |
| 0x75940 | 0xF5940 | EXT-0359 | EGR temperature map | 6×5 | 1*x+0 Mass airflow correction | 0 | EXT / medium |
| 0x759FE | 0xF59FE | EXT-0347 | EGR Engine temp correction - Target-value map (VP44) | 2×2 | 0.1*x+0 Target air quantity (mg/stroke air) | 0 | EXT / medium |
| 0x75DFC | 0xF5DFC | EXT-0349 | EGR overrun shutdown upper treshold curve (arwREGSBN) | 1×5 | 1*x+0 Engine speed (rpm) | 0 | EXT / medium |
| 0x75E32 | 0xF5E32 | EXT-0355 | EGR shutdown treshold - lower hysteresis | 1×20 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x75E86 | 0xF5E86 | EXT-0357 | EGR shutdown treshold - upper hysteresis | 1×20 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x76050 | 0xF6050 | EXT-0335 | EGR Air linearization map (arwLMBLIKL) | 1×13 | 0.1*x+0 Air flow (kg/h) | 0 | EXT / medium |
| 0x760FA | 0xF60FA | EXT-0329 | EGR control small-quantity on characteristic line (arwREG1KL) | 1×10 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x7613E | 0xF613E | EXT-0353 | EGR PWM Basic Map (arwSTTVKF) | 10×10 | 0.01*x+0 EGR PWM (%) | 0 | EXT / medium |
| 0x762FE | 0xF62FE | EXT-0363 | Parallel control air quantity correction curve (arwMLTVKL) | 1×5 | 0.01*x+0 Pulse duty factor (%) | 0 | EXT / medium |
| 0x76318 | 0xF6318 | EXT-0341 | EGR Basic-Control for actuator 2 map | 2×2 | 0.01*x+0 Actuator Duty cycle (%) | 0 | EXT / medium |
| 0x76484 | 0xF6484 | EXT-0345 | EGR Engine temp correction - map | 2×2 | 0.01*x+0 Correction factor (%) | 0 | EXT / medium |
| 0x76550 | 0xF6550 | EXT-0351 | EGR Pressure correction map | 2×2 | 0.01*x+0 Correction (%) | 0 | EXT / medium |
| 0x766EA | 0xF66EA | EXT-0337 | EGR aroREG_1 - Linearization map 1 | 2×2 | 0.01*x+0 Manipulated variable (%) | 0 | EXT / medium |
| 0x76866 | 0xF6866 | EXT-0339 | EGR aroREG_1 - Linearization map 2 | 2×2 | 0.01*x+0 Maniputated variable (%) | 0 | EXT / medium |
| 0x77E66 | 0xF7E66 | EXT-0361 | Map- EGR cooler bypass switch-on line (arwERGnEin) | 1×8 | 0.1*x+0 Air (mg/stroke) | 0 | EXT / medium |

### Fuel quantity (53)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x6C03A | 0xEC03A | EXT-0187 | Engine temp dependent - Starter motor after-time disengagement engine speed characteristic map (mrwSTNO_KL) | 1×5 | 1*x+0 Engine speed (rpm) | 0 | EXT / medium |
| 0x6C052 | 0xEC052 | EXT-0189 | Engine temp dependent - Starter motor disengagement engine speed characteristic map (mrwSTNB_KL) | 1×5 | 1*x+0 Engine speed (rpm) | 0 | EXT / medium |
| 0x6C074 | 0xEC074 | EXT-0183 | Delay - Starting IQ after startup (mrwSTMFRKL) | 1×10 | 0.01*x+0 Time (s) | 0 | EXT / medium |
| 0x6C09C | 0xEC09C | EXT-0205 | Pedal position linearization map (mrwADR_KL) | 1×8 | 1*x+0 Engine speed (rpm) | 0 | EXT / medium |
| 0x6C406 | 0xEC406 | EXT-0217 | mrw Map - AG4 Transmission downshift map (mrwM_ER_KF) | 10×10 | 0.01*x+0 IQ (mg/stroke) | 0 | EXT / medium |
| 0x6C4FE | 0xEC4FE | EXT-0219 | mrw Map - AG4 Transmission upshift map (mrwM_EH_KF) | 10×10 | 0.01*x+0 IQ (mg/stroke) | 0 | EXT / medium |
| 0x6C5E0 | 0xEC5E0 | EXT-0157 | Starting torque quantity characterization (mrwANFAHKL) | 1×11 | 0.01*x+0 Air flow (mg/stroke) | 0 | EXT / medium |
| 0x6C636 | 0xEC636 | CK-0070 | Inverse driver wish | 16×12 | 0.01*x+0 Throttle  position | 0 | CK / high |
| 0x6C8FE | 0xEC8FE | CK-0071 | Driver wish | 8×16 | 0.01*x+0 Requested IQ (mg) | 0 | CK / low |
| 0x6CB38 | 0xECB38 | CK-0072 | Start IQ (1) | 9×8 | 0.01*x+0 Requested IQ (mg) | 0 | CK / low |
| 0x6CC1A | 0xECC1A | CK-0073 | Start IQ (2) | 9×8 | 0.01*x+0 Requested IQ (mg) | 0 | CK / low |
| 0x6CCDA | 0xECCDA | CK-0074 | Idle RPM (1) | 1×2 | 1*x+0 Target engine speed | 0 | CK / high |
| 0x6CCFC | 0xECCFC | EXT-0141 | Limiter Pre injection ramp-slope by water temperature (mrwVEBsLKL) | 1×3 | 0.5*x+0 limit (mg/stroke per second) | 0 | EXT / medium |
| 0x6D03C | 0xED03C | EXT-0215 | ASG-ECO Mode torque limiter (mrwBDB2_KL) | 1×12 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x6D064 | 0xED064 | EXT-0155 | Speed dependent - Quantity limit treshold with active VE (mrwBMVE_KL) | 1×6 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x6D0BC | 0xED0BC | EXT-0149 | Limiter Smoke map selector (mrwBRA_KL) | 1×3 | 0.00390625*x+0 Selected map | 0 | EXT / medium |
| 0x6D5F8 | 0xED5F8 | EXT-0181 | Deactivation of drag torque limitation due to red thrust monitor (mrwRSch_KL) | 1×2 | 0.0001*x+0 Deactivation | 0 | EXT / medium |
| 0x6D7B4 | 0xED7B4 | CK-0078 | IQ by MAP limiter | 10×16 | 0.01*x+0 Maximum IQ (mg) | 0 | CK / high |
| 0x6D986 | 0xED986 | EXT-0225 | Altitude dependent - Smoke turbo boost limit positive ramp (mrwTSADpKL) ? | 1×6 | 0.5*x+0 Limit (mg/stroke/s) | 0 | EXT / medium |
| 0x6D9A4 | 0xED9A4 | EXT-0227 | IAT dependent - Smoke/Boost correction (mrwTSTLKL) | 1×7 | 0.0001*x+0 Value | 0 | EXT / medium |
| 0x6D9CE | 0xED9CE | EXT-0203 | Oil temperature overheat protection map (mrwBOEL_KF) | 5×5 | 0.0001*x+0 Correction | 0 | EXT / medium |
| 0x6DAC6 | 0xEDAC6 | EXT-0165 | Altitude dependent speed correction map (mrwBATM_KF) | 5×5 | 0.0001*x+0 Correction | 0 | EXT / medium |
| 0x6DC52 | 0xEDC52 | EXT-0209 | Speed dependent - IQ limit in case of error (mrwBEM_KL) | 1×6 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x6DC8E | 0xEDC8E | EXT-0153 | mrw Map -  Injected Fuel Volume Correction at 100°C (mrwKTB_KF) | 10×10 | 0.01*x+0 IQ correction (mg/st) | 0 | EXT / medium |
| 0x6DE4E | 0xEDE4E | EXT-0197 | Map- ARD shaper gradient bandwidth negative trend - positive offset (mrwFNoO_KL) | 1×8 | 0.01*x+0 Injected Quantity (mg/stroke) | 0 | EXT / medium |
| 0x6DE72 | 0xEDE72 | EXT-0195 | Map- ARD shaper gradient bandwidth negative trend - negative offset (mrwFNoU_KL) | 1×8 | 0.01*x+0 Injected Quantity (mg/stroke) | 0 | EXT / medium |
| 0x6DE96 | 0xEDE96 | EXT-0201 | Map- ARD shaper gradient bandwidth positive trend - positive offset (mrwFPoO_KL) | 1×8 | 0.01*x+0 Injected Quantity (mg/stroke) | 0 | EXT / medium |
| 0x6DEBA | 0xEDEBA | EXT-0199 | Map- ARD shaper gradient bandwidth positive trend - negative offset (mrwFPoU_KL) | 1×8 | 0.01*x+0 Injected Quantity (mg/stroke) | 0 | EXT / medium |
| 0x6DED6 | 0xEDED6 | EXT-0175 | ARD drivers wish limiter line (mrwFFBgrKL) | 1×4 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x6DEEC | 0xEDEEC | EXT-0171 | ARD Disturbance controller - Standard operation lower limit (mrwARDSuKL) | 1×5 | 0.01*x+0 Amount of intervention (mg/stroke) | 0 | EXT / medium |
| 0x6DF04 | 0xEDF04 | EXT-0173 | ARD Disturbance controller - Standard operation upper limit (mrwARDSoKL) | 1×5 | 0.01*x+0 Amount of intervention (mg/stroke) | 0 | EXT / medium |
| 0x6DF1C | 0xEDF1C | EXT-0167 | ARD Disturbance controller - Load impact detected lower limit (mrwARDDuKL) | 1×5 | 0.01*x+0 Amount of intervention (mg/stroke) | 0 | EXT / medium |
| 0x6DF34 | 0xEDF34 | EXT-0169 | ARD Disturbance controller - Load impact detected upper limit (mrwARDDoKL) | 1×5 | 0.01*x+0 Amount of intervention (mg/stroke) | 0 | EXT / medium |
| 0x6DFBC | 0xEDFBC | EXT-0213 | Torque moment driving behavior map (mrwFGFVHKF) | 8×12 | 0.01*x+0 Torque (nm) | 0 | EXT / medium |
| 0x6E08C | 0xEE08C | EXT-0179 | Conversion filter characteristic map (mrwFVHFIKL) | 1×6 | 3.0517578e-05*x+0 - | 0 | EXT / medium |
| 0x6E0AA | 0xEE0AA | EXT-0143 | Water temp dependent - Maximum deviation factor b/w internal/external transmission (mrwFVHGDKL) | 1×7 | 0.0001*x+0 Deviation | 0 | EXT / medium |
| 0x6E0E8 | 0xEE0E8 | EXT-0159 | Fuel tank inlet temp overheat protection map (mrwBTT_KF) | 10×10 | 0.0001*x+0 | 0 | EXT / medium |
| 0x6E1E0 | 0xEE1E0 | EXT-0161 | Fuel Temperature overheating protection map (mrwBKT_KF) | 10×10 | 0.0001*x+0 | 0 | EXT / medium |
| 0x6E2CE | 0xEE2CE | EXT-0163 | Acceleration limitation map (mrwBdn_KF) | 5×10 | 0.01*x+0 IQ Limit (mg/stroke) | 0 | EXT / medium |
| 0x6E34A | 0xEE34A | EXT-0151 | Map - Boundary acceleration limited quantity curve (mrwBdnN_KL) | 1×10 | 0.0001*x+0 Correction factor | 0 | EXT / medium |
| 0x71C76 | 0xF1C76 | EXT-0147 | Calculation of specific consuption (for CAN) (mrwKFVB_KF) | 11×8 | 0.0002*x+0 IQ to Nm ratio (mg/stroke/Nm) | 0 | EXT / medium |
| 0x75360 | 0xF5360 | EXT-0207 | Smooth-running controler LRR limiting amount characteristic (mrwLRR_BGR) | 1×4 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x75F12 | 0xF5F12 | EXT-0223 | Altitude dependent - Smoke turbo boost limit negative ramp (mrwTSADnKL) ? | 1×6 | 0.5*x+0 Limit (mg/stroke/s) | 0 | EXT / medium |
| 0x77394 | 0xF7394 | EXT-0139 | Air conditioning torque requirement map (mrwKLMD_KF) | 4×4 | 0.1*x+0 Torque loss due to air conditioning (NM) | 0 | EXT / medium |
| 0x77448 | 0xF7448 | EXT-0193 | Generator load torque loss map (mrwDFMD_KF) | 7×7 | 0.1*x+0 Torque loss (nm) | 0 | EXT / medium |
| 0x7757C | 0xF757C | CK-0127 | Idle RPM (2) | 1×2 | 1*x+0 Target engine speed | 0 | CK / high |
| 0x775AA | 0xF75AA | EXT-0145 | Water temp dependent -  LLR-Integrator initial value characteristic line (mrwSTINILL) | 1×7 | 0.01*x+0 Value | 0 | EXT / medium |
| 0x775CE | 0xF75CE | EXT-0177 | ARD limitation offset for limiting amount (mrwABegOKL) | 1×5 | 0.01*x+0 Injected quantity offset (mg/stroke) | 0 | EXT / medium |
| 0x775E8 | 0xF75E8 | EXT-0191 | Engine temperature-dependent idle start speed curve (mrwLLW_KL) | 1×6 | 1*x+0 Engine speed (rpm) | 0 | EXT / medium |
| 0x78444 | 0xF8444 | EXT-0211 | Target idle speed map (mrwWTAD_KF) | 4×5 | 1*x+0 Target speed (rpm) | 0 | EXT / medium |
| 0x7847A | 0xF847A | EXT-0185 | Engine temp dependent - Idle speed maximum revolutions after start count curve (mrwWTUMDKL) | 1×5 | 1*x+0 Revolutions | 0 | EXT / medium |
| 0x7B66E | 0xFB66E | EXT-0221 | Boost intake manifold vacuum detection curve (mrwLDFU_KL) | 1×10 | 1*x+0 Pressure difference (mbar) | 0 | EXT / medium |
| 0x7B69A | 0xFB69A | EXT-0229 | Map - Boost intake manifold vacuum state cancellation curve (mrwLDFO_KL) | 1×10 | 1*x+0 Pressure difference (mbar) | 0 | EXT / medium |

### Glow (6)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x7801E | 0xF801E | EXT-0459 | Glowplug control - Afterglow period (gswGS_NGKL) | 1×4 | 0.01*x+0 Period (s) | 0 | EXT / medium |
| 0x7803C | 0xF803C | EXT-0465 | Pre-glow map | 5×2 | 0.01*x+0 Time (sec) | 0 | EXT / medium |
| 0x7809C | 0xF809C | EXT-0457 | Glow plugs glow control map | 6×6 | 0.01*x+0 Glow plug cycle (%) | 0 | EXT / medium |
| 0x780F0 | 0xF80F0 | EXT-0461 | Glowplug control - glow period time in area 1 (gswGS_t1KL) | 1×4 | 0.01*x+0 Period (s) | 0 | EXT / medium |
| 0x78104 | 0xF8104 | EXT-0463 | Glowplug control - Indicator glow period (gswGAZ_KL) | 1×4 | 0.01*x+0 Period (s) | 0 | EXT / medium |
| 0x78116 | 0xF8116 | EXT-0455 | Glow intermediate glowing state time line (gswGS_T1ZG) | 1×3 | 0.01*x+0 Wait time (s) | 0 | EXT / medium |

### Injection & pump (53)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x7430E | 0xF430E | EXT-0263 | Fuel temperature correction curve (zmwMKorKL) | 1×10 | 0.1*x+0 Corrected fuel Temperature (°C) | 0 | EXT / medium |
| 0x74376 | 0xF4376 | CK-0107 | BIP SOI Correction Map (zmwBPKorKF) | 8×10 | 0.00390625*x+0 BIP calculation | 0 | CK / high |
| 0x74454 | 0xF4454 | EXT-0319 | Twisted camshaft torsion correction angle map (zmwNWkoKL) | 1×7 | 0.0234375*x+0 Correction (°) | 0 | EXT / medium |
| 0x74492 | 0xF4492 | CK-0109 | Injector duration 00 | 10×10 | 0.023438*x+0 Duration (crankshaft degrees) | 0 | CK / high |
| 0x745A0 | 0xF45A0 | CK-0110 | Injector duration 01 | 16×15 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | CK / low |
| 0x74826 | 0xF4826 | CK-0111 | Injector duration 02 | 16×15 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | CK / low |
| 0x74AAC | 0xF4AAC | CK-0112 | Injector duration 03 | 16×15 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | CK / low |
| 0x74D32 | 0xF4D32 | CK-0113 | Injector duration 04 | 16×15 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | CK / low |
| 0x74FA2 | 0xF4FA2 | CK-0114 | Injector duration 05 | 10×10 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | CK / high |
| 0x750D4 | 0xF50D4 | CK-0115 | Expected fuel temperature (zmwMKBT_KF) | 8×8 | 0.1*x+-273.1 Fuel temperature °C | 0 | CK / high |
| 0x7521E | 0xF521E | CK-0117 | Selector for injector duration | 1×6 | 0.00390625*x+0 Map index | 0 | CK / high |
| 0x7523A | 0xF523A | EXT-0261 | BIP Start-up max Battery voltage dependent line (zmwBPAnIKL) | 1×6 | 0.0332942326*x+0 Maximum Amps driveable by Injector (A) | 0 | EXT / medium |
| 0x75314 | 0xF5314 | EXT-0307 | Map - Minimum IQ control lower treshold (zmwMEmi0KL) | 1×10 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x75340 | 0xF5340 | EXT-0309 | Map - Minimum IQ control upper treshold (zmwMEmi1KL) | 1×10 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x78570 | 0xF8570 | EXT-0295 | Injection dynamic advance map 00 | 14×16 | 0.023437*x+-78 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x78730 | 0xF8730 | EXT-0297 | Injection dynamic advance map 01 | 14×16 | 0.023437*x+-78 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x788F0 | 0xF88F0 | EXT-0299 | Injection dynamic advance map 02 | 14×16 | 0.023437*x+-78 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x78AB0 | 0xF8AB0 | EXT-0301 | Injection dynamic advance map 03 | 14×16 | 0.023437*x+-78 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x78C70 | 0xF8C70 | EXT-0303 | Injection dynamic advance map 04 | 14×16 | 0.023437*x+-78 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x78E3E | 0xF8E3E | EXT-0305 | Injector dynamic advance selector map (fnwSWDY_KL) | 1×5 | 0.00390625*x+0 Dynamic advance map selected | 0 | EXT / medium |
| 0x78E48 | 0xF8E48 | CK-0128 | Start of injection (SOI) -20 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x79008 | 0xF9008 | CK-0129 | Start of injection (SOI) -10 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x791C8 | 0xF91C8 | CK-0130 | Start of injection (SOI) 0 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x79388 | 0xF9388 | CK-0131 | Start of injection (SOI) 10 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x79548 | 0xF9548 | CK-0132 | Start of injection (SOI) 20 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x79708 | 0xF9708 | CK-0133 | Start of injection (SOI) 30 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x798C8 | 0xF98C8 | CK-0134 | Start of injection (SOI) 45 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x79A88 | 0xF9A88 | CK-0135 | Start of injection (SOI) 60 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x79C48 | 0xF9C48 | CK-0136 | Start of injection (SOI) 76 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x79E08 | 0xF9E08 | CK-0137 | Start of injection (SOI) 89 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x79FE0 | 0xF9FE0 | EXT-0313 | Selector for start of injection map (fnwSWGK_KL) | 1×10 | 0.00390625*x+0 Selected Map | 0 | EXT / medium |
| 0x79FF4 | 0xF9FF4 | EXT-0283 | Injection correction map (Height) 00 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x7A1B4 | 0xFA1B4 | EXT-0285 | Injection correction map (Height) 01 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x7A374 | 0xFA374 | EXT-0287 | Injection correction map (Height) 02 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x7A534 | 0xFA534 | EXT-0289 | Injection correction map (Height) 03 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x7A6F4 | 0xFA6F4 | EXT-0291 | Injection correction map (Height) 04 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x7A8B4 | 0xFA8B4 | EXT-0293 | Injection correction map (Height) 05 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x7AA84 | 0xFAA84 | EXT-0259 | Altitude dependent - SOI Pressure correction map selector (fnwSWAD_KL) | 1×6 | 0.00390625*x+0 fnwSWADxKR map | 0 | EXT / medium |
| 0x7AA90 | 0xFAA90 | EXT-0273 | Injection correction map (Air Temperature) 00 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x7AC50 | 0xFAC50 | EXT-0275 | Injection correction map (Air Temperature) 01 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x7AE10 | 0xFAE10 | EXT-0277 | Injection correction map (Air Temperature) 02 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x7AFD0 | 0xFAFD0 | EXT-0279 | Injection correction map (Air Temperature) 03 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x7B19C | 0xFB19C | EXT-0281 | Injection correction map (Air temperature) selector (fnwSWLT_KL) | 1×4 | 0.00390625*x+0 Selected map | 0 | EXT / medium |
| 0x7B1A4 | 0xFB1A4 | EXT-0265 | Injection advance at start map 00 | 10×6 | 0.0234375*x+-78 Crankshaft degrees (°) | 0 | EXT / medium |
| 0x7B21C | 0xFB21C | EXT-0267 | Injection advance at start map 01 | 10×6 | 0.0234375*x+-78 Crankshaft degrees (°) | 0 | EXT / medium |
| 0x7B294 | 0xFB294 | EXT-0269 | Injection advance at start map 02 | 10×6 | 0.0234375*x+-78 Crankshaft degrees (°) | 0 | EXT / medium |
| 0x7B30C | 0xFB30C | EXT-0271 | Injection advance at start map 03 | 10×6 | 0.0234375*x+-78 Crankshaft degrees (°) | 0 | EXT / medium |
| 0x7B390 | 0xFB390 | EXT-0311 | Pressure - Injection advance at start map selector (fnwSWST_KL) | 1×4 | 0.00390625*x+0 Selected map | 0 | EXT / medium |
| 0x7B3D2 | 0xFB3D2 | CK-0138 | SOI limiter (temperature) | 11×14 | -0.023437*x+78 SOI limit (degrees) | 0 | CK / high |
| 0x7B52E | 0xFB52E | EXT-0315 | Start of delivery ATM pressure correction map (fnwSWSN_KF) | 8×8 | 0.0234375*x+0 Crankshaft Degrees | 0 | EXT / medium |
| 0x7B5D6 | 0xFB5D6 | EXT-0317 | Start of delivery turn swell map 00 (fnwUMDR_KF / fnwUMRMEKF) | 8×8 | 1*x+0 Number of engine rotations | 0 | EXT / medium |
| 0x7BA86 | 0xFBA86 | EXT-0323 | Overboost debouncing limit (zmwVETSuKF) | 10×10 | 10*x+0 Turbo debouncing time (ms) | 0 | EXT / medium |
| 0x7BB7E | 0xFBB7E | EXT-0321 | Limit of overboost protection (zmwVEPLSKF) | 10×10 | 1*x+0 Pressure limit (mbar) | 0 | EXT / medium |

### Limits (6)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x6C0BC | 0xEC0BC | EXT-0325 | Torque limiter - Min map | 2×2 | 0.01*x+0 Torque limit (mg/stroke) | 0 | EXT / medium |
| 0x6C3CE | 0xEC3CE | EXT-0327 | Torque limiter - Min map PI | 2×2 | 0.01*x+0 Torque limit (mg/stroke) | 0 | EXT / medium |
| 0x6CF82 | 0xECF82 | CK-0075 | Torque limiter | 21×3 | 0.01*x+0 Maximum IQ (mg) | 0 | CK / low |
| 0x6D0C2 | 0xED0C2 | CK-0076 | Smoke limiter | 13×16 | 0.01*x+0 Maximum IQ (mg) | 0 | CK / high |
| 0x71D74 | 0xF1D74 | CK-0082 | Left Foot Brake Switch (1 = ON (default), 0 = OFF) | 1×1 | 1*x+0 | 1 | CK / high |
| 0x740F6 | 0xF40F6 | CK-0105 | SVRL (Single Value Rev Limiter ) | 1×1 | 1*x+0 | 0 | CK / high |

### Other (3)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x6E45E | 0xEE45E | EXT-0469 | Gate array response (edwGAR_KL) | 1×2 | 1*x+0 response | 0 | EXT / medium |
| 0x7826C | 0xF826C | EXT-0471 | Motor mount contol duty cycle (mlwTW_KF) | 5×11 | 1*x+0 Duty cycle (%) | 0 | EXT / medium |
| 0x78302 | 0xF8302 | EXT-0473 | Engine Oil thermal load map (siwOEL_tKF) | 8×8 | 1*x+0 Engine Oil thermal load index (counts into variable oil change interval) | 0 | EXT / medium |

### Sensors (28)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x6D638 | 0xED638 | CK-0077 | MAF airmass correction by temperature | 10×16 | 0.1*x+0 Corrected Airflow (mg/stroke) | 0 | CK / high |
| 0x6E4D2 | 0xEE4D2 | EXT-0383 | Atmospheric pressure linearization map (anwBRE_KL) | 1×2 | 1*x+0 Atmospheric pressure (mBar) | 0 | EXT / medium |
| 0x6E4DE | 0xEE4DE | CK-0079 | MAP linearization | 1×2 | 1*x+0 | 0 | CK / high |
| 0x6E4F2 | 0xEE4F2 | EXT-0403 | Speed dependent - Ratiometric processing memory factor HFM5 line (anwGFH51KL) | 1×6 | 3.0517578e-05*x+0 - | 0 | EXT / medium |
| 0x6E506 | 0xEE506 | EXT-0405 | Voltage linearization map - battery (not active) (anwUBAT_KL) | 1×2 | 1*x+0 Linearized value | 0 | EXT / medium |
| 0x6E512 | 0xEE512 | EXT-0407 | Voltage linearization map - reference (not active) (anwREF_KL) | 1×2 | 1*x+0 Linearized value | 0 | EXT / medium |
| 0x6E51E | 0xEE51E | EXT-0385 | Brake light switch linearization map (anwBRE_KL) | 1×2 | 1*x+0 Linearization (not active) | 0 | EXT / medium |
| 0x6E52E | 0xEE52E | EXT-0401 | PGS linearization (not active) (anwPGS_KL) | 1×4 | 0.01*x+0 % | 0 | EXT / medium |
| 0x6E556 | 0xEE556 | EXT-0381 | Analog/digital converter linearization map (anwTAD_KL) | 1×2 | 1*x+0 Linearization (not active) | 0 | EXT / medium |
| 0x6E562 | 0xEE562 | EXT-0367 | Refrigerant pressure linearization map (anwKMD_KL) | 1×2 | 0.002*x+0 Refrigerant pressure (Bar) | 0 | EXT / medium |
| 0x730D8 | 0xF30D8 | CK-0085 | VCDS Diagnostic MAF Limit 1 | 1×1 | 0.025*x+-1.225 | 0 | CK / high |
| 0x7310C | 0xF310C | CK-0091 | VCDS Diagnostic MAF Limit 2 | 1×1 | 0.025*x+-1.225 | 0 | CK / high |
| 0x73478 | 0xF3478 | CK-0101 | VCDS Diagnostic MAF Display offset | 1×1 | 1*x+0 | 0 | CK / high |
| 0x73FA0 | 0xF3FA0 | CK-0104 | MAF linearization | 1×32 | 1*x+0 | 0 | CK / high |
| 0x753FC | 0xF53FC | EXT-0371 | Water temperature compensation map (anwWTFkoKF) | 4×6 | 0.1*x+0 Compensation (°C) | 0 | EXT / medium |
| 0x75EC6 | 0xF5EC6 | EXT-0375 | Delay - EGR start time after startup (anwANSTWKL) | 1×10 | 0.01*x+0 Time (s) | 0 | EXT / medium |
| 0x774F4 | 0xF74F4 | CK-0126 | MAF correction by temperature 00 | 8×8 | 0.01*x+0 Limit | 0 | CK / high |
| 0x7B6C2 | 0xFB6C2 | EXT-0395 | Oil temperature sensor linearization map (anwOTF_KL) | 1×2 | 0.1*x+-273.1 Oil Temperature (°C) | 0 | EXT / medium |
| 0x7B730 | 0xFB730 | EXT-0399 | Oil temperature subst. value curve (anwO_VBtKL) | 1×5 | 0.1*x+0 Oil temperature substitute added value (°C) | 0 | EXT / medium |
| 0x7B748 | 0xFB748 | EXT-0397 | Oil temperature subst. value curve (anwO_LUrKL) | 1×5 | 0.1*x+0 Oil temperature substitute added value (°C) | 0 | EXT / medium |
| 0x7B77A | 0xFB77A | EXT-0369 | Cylinder head water temperature sensor linearization (anwWTF_KL) | 1×18 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x7B7E2 | 0xFB7E2 | EXT-0387 | Air temperature sensor linearization (anwLTF_KL) | 1×18 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x7B84A | 0xFB84A | EXT-0377 | Fuel temperature sensor linearization (anwKTF_KL) | 1×18 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x7B8B2 | 0xFB8B2 | EXT-0393 | Intake manifold temperature sensor linearization (anwSTF_KL) | 1×18 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x7B90C | 0xFB90C | EXT-0373 | Water temperature sensor linearization map | 1×25 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x7B956 | 0xFB956 | EXT-0391 | Heating linearization map (anwHZA_KL) | 1×10 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x7B9A0 | 0xFB9A0 | EXT-0379 | Ambient temperature sensor linearization map | 1×25 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x7B9E2 | 0xFB9E2 | EXT-0389 | Digital/analog Temperature correction map (anwUTF_KL) | 1×6 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |

### Transmission (2)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x6D5BE | 0xED5BE | EXT-0409 | CVT Transmission drag torque limitation map | 5×5 | 0.0001*x+0 Correction | 0 | EXT / medium |
| 0x6E472 | 0xEE472 | EXT-0411 | Kienzle tachograph route factor characteristic curve (fgwSF_KL) | 1×6 | 1*x+0 Imp/m | 0 | EXT / medium |

## Codeblock 3 — '4x4' (CK catalogue label; alternate bank)

Physical window 0x4C000–0x5BFFF, body 0x50000, DPP0=0x34. The codeblock number 3 is firmware-verified by the byte at file 0x51B62. The '4x4' variant has CK-definition support but no firmware coding byte was found; the populated banks are near-identical. Also labelled codeblock 2, manual by the suite mm_core and reference mappack.

### Boost (22)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x51B96 | 0xD1B96 | CK-0012 | SVBL Boost limiter | 1×1 | 1*x+0 | 0 | CK / high |
| 0x51FAA | 0xD1FAA | CK-0014 | Boost correction by temperature | 10×16 | 1*x+0 Boost limit (mbar) | 0 | CK / high |
| 0x55F56 | 0xD5F56 | EXT-0256 | Map- Boost shutdown freezing time characteristic (ldwVZDZ_KL) | 1×8 | 0.0001*x+0 Factor | 0 | EXT / medium |
| 0x55F7A | 0xD5F7A | EXT-0250 | Boost shutdown freeze time curve (ldwVZAR_KL) | 1×8 | 0.01*x+0 Freeze time (s) | 0 | EXT / medium |
| 0x569FA | 0xD69FA | EXT-0232 | Boost correction by water temperature (ldwTW_KF) | 8×8 | 0.01*x+0 Limitation of Boost (in %) | 0 | EXT / medium |
| 0x56AA2 | 0xD6AA2 | EXT-0248 | Boost correction basic setpoint map (ldwTWGRDKF) | 8×8 | 1*x+0 Boost correction (mbar) | 0 | EXT / medium |
| 0x56B46 | 0xD6B46 | CK-0050 | PID map - I amplification (ldwIRfakKL) | 1×16 | 0.0001*x+0 Output PID value multiplication | 0 | CK / high |
| 0x56B76 | 0xD6B76 | EXT-0258 | Speed dependent - Boost actuator lower limit line (ldwGRminKL) | 1×6 | 0.01*x+0 Actuator treshold (%) | 0 | EXT / medium |
| 0x56BCE | 0xD6BCE | EXT-0240 | Boost actuator upper limit curve (ldwDRmaxKL) | 1×16 | 0.01*x+0 Actuator limit (%) | 0 | EXT / medium |
| 0x56C12 | 0xD6C12 | CK-0051 | PID map - D amplification (ldwDRfakKL) | 1×16 | 0.0001*x+0 Output PID value multiplication | 0 | CK / high |
| 0x56C56 | 0xD6C56 | CK-0052 | PID map - DT1 memory factor (ldwDR_gfKL) | 1×16 | 0.0001*x+0 Output PID value multiplication | 0 | CK / high |
| 0x56C7E | 0xD6C7E | EXT-0238 | Atmospheric pressure correction linearization map (ldwLDBdPKL) | 1×2 | 1*x+0 Atmospheric pressure (mBar) | 0 | EXT / medium |
| 0x56CBE | 0xD6CBE | CK-0053 | Boost target map | 10×16 | 1*x+0 Boost target (mbar) | 0 | CK / high |
| 0x56EDE | 0xD6EDE | EXT-0254 | IAT dependent - Injection correction (ldwTLUEKL) | 1×7 | 0.0001*x+0 Correction | 0 | EXT / medium |
| 0x56F10 | 0xD6F10 | CK-0054 | PID map - P amplification (ldwPRfakKL) | 1×16 | 0.0001*x+0 Output PID value multiplication | 0 | CK / high |
| 0x56F48 | 0xD6F48 | EXT-0234 | Boost pressure control OFF treshold line (ldwREG0WKL) | 1×10 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x56F74 | 0xD6F74 | EXT-0236 | Boost pressure control ON treshold line (ldwREG1KL) | 1×10 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x5717C | 0xD717C | EXT-0252 | IAT dependent - Boost correction (ldwTVTLKL) | 1×7 | 0.0001*x+0 Correction | 0 | EXT / medium |
| 0x571A2 | 0xD71A2 | EXT-0242 | Boost control - cold start shutdown water characteristic map (ldwKSTWKL) | 1×10 | 0.01*x+0 Boost switch-off time (s) | 0 | EXT / medium |
| 0x572B4 | 0xD72B4 | CK-0056 | Boost limit map | 10×10 | 1*x+0 Maximum boost pressure (mbar) | 0 | CK / high |
| 0x5849C | 0xD849C | EXT-0244 | Boost control - maximum positive deviation (ldwRMXpRKL) | 1×10 | 1*x+0 Maximum deviation (mbar) | 0 | EXT / medium |
| 0x584C8 | 0xD84C8 | EXT-0245 | Boost control -(fakemap probably) | 1×10 | 1*x+0 | 0 | EXT / medium |

### Climate (1)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x5800C | 0xD800C | EXT-0468 | AC Compressor water temperature switch-off limit line (klwWTab_KL) | 1×3 | 0.1*x+-273.1 Water temperature treshold (°C) | 0 | EXT / medium |

### Cooling (21)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x5761C | 0xD761C | EXT-0446 | Water temperature basic setpoint - cooler basic map (kuwGRD_KF) | 8×8 | 0.1*x+-273.1 Temprature setpoint for cylinder head (°C) | 0 | EXT / medium |
| 0x5776C | 0xD776C | EXT-0422 | Cooler setpoint correction map 2 (kmwKOR2_KF) | 8×8 | 0.1*x+-273.1 Output Temperature (°C) | 0 | EXT / medium |
| 0x577FA | 0xD77FA | EXT-0414 | Coolant setpoint - Heating requirement maximum selection curve (kmwKOR5_KL) | 1×5 | 0.1*x+-273.1 Set temperature (°C) | 0 | EXT / medium |
| 0x57812 | 0xD7812 | EXT-0418 | Coolant setpoint Oil temperature correction curve (kmwKOR3_KL) | 1×5 | 0.1*x+-273.1 Temperature correction (°C) | 0 | EXT / medium |
| 0x5782A | 0xD782A | EXT-0416 | Coolant setpoint - No climatronic correction characteristic map (kmwKOR4_KL) | 1×5 | 0.1*x+-273.1 Set Temperature (°C) | 0 | EXT / medium |
| 0x5785C | 0xD785C | EXT-0444 | Relative cooling requirement control map (kuwSTEU_KF) | 8×8 | 1*x+0 Desired cooling power (W) | 0 | EXT / medium |
| 0x57904 | 0xD7904 | EXT-0448 | Water temperature basic setpoint - target will map 1 (kuwSOLL1KF) | 8×8 | 0.1*x+-273.1 Load-dependent output Temperature (°C) | 0 | EXT / medium |
| 0x57A54 | 0xD7A54 | EXT-0442 | Radiator fan-caster correction map 2 (kuwNLKORK2) | 8×8 | 1*x+0 Correction (s) | 0 | EXT / medium |
| 0x57AFC | 0xD7AFC | EXT-0438 | Radiator after-run pump time (kuwNLGRDKF) | 8×8 | 0.02*x+0 Run time (s) | 0 | EXT / medium |
| 0x57C5E | 0xD7C5E | EXT-0432 | Hydraulic cooling fan basic speed map (kuwHyGRDKF) | 8×8 | 1*x+0 Fan speed (rpm) | 0 | EXT / medium |
| 0x57D06 | 0xD7D06 | EXT-0434 | Hydraulic fan speed normalization map (kuwHyLFTKF) | 8×8 | 1*x+0 Offset correction | 0 | EXT / medium |
| 0x57DAE | 0xD7DAE | EXT-0428 | Electric cooling fan basic speed map (kuwElGRDKF) | 8×8 | 1*x+0 Fan speed (rpm) | 0 | EXT / medium |
| 0x57E42 | 0xD7E42 | EXT-0430 | Electric fan speed characterization curve (kuwElLFTKL) | 1×8 | 0.01*x+0 Duty cycle (%) | 0 | EXT / medium |
| 0x57E86 | 0xD7E86 | EXT-0420 | Cooler refrigerant pressure characteristic line (kuwKVM_KL) | 1×6 | 1*x+0 Cooling capacity (W) | 0 | EXT / medium |
| 0x57EDA | 0xD7EDA | EXT-0424 | Cooling fan demand map | 6×6 | 1*x+0 Output demand (W) | 0 | EXT / medium |
| 0x57F4A | 0xD7F4A | EXT-0440 | Radiator fan-caster correction map (kuwNLKORKF) | 8×8 | 1*x+0 Correction (s) | 0 | EXT / medium |
| 0x57FDE | 0xD7FDE | EXT-0436 | Oil temperature correction line for overrun (kuwNLOELKL) | 1×8 | 0.02*x+0 Correction (s) | 0 | EXT / medium |
| 0x58134 | 0xD8134 | EXT-0426 | Cooling water heating characteristic map (khwKHTL_KL) | 1×10 | 0.1*x+-273.1 Temperature treshold (°C) | 0 | EXT / medium |
| 0x58180 | 0xD8180 | EXT-0454 | Speed dependent - Heating generator on treshold line (khwKH_ZUKL) | 1×6 | 0.01*x+0 Generator treshold (%) | 0 | EXT / medium |
| 0x581D4 | 0xD81D4 | EXT-0452 | Speed dependent - Heating generator off treshold line (khwKH_ABKL) | 1×6 | 0.01*x+0 Generator treshold (%) | 0 | EXT / medium |
| 0x58230 | 0xD8230 | EXT-0450 | Engine-off command delay time characteristic map (khwUTF_KL) | 1×10 | 0.1*x+0 Time to engine-off (s) | 0 | EXT / medium |

### Detected maps (18)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x4CD2A | 0xCCD2A | EXT-0476 | Water temperature dependent load IQ increase | 6×10 | 0.01*x+0 IQ (mg/stroke) | 0 | EXT / medium |
| 0x4DD78 | 0xCDD78 | EXT-0480 | ARD Ramp rate load change - negative quantity trend | 5×8 | 0.15*x+0 mg/stroke per second | 0 | EXT / medium |
| 0x4DDEA | 0xCDDEA | EXT-0482 | ARD Ramp rate load change - positive quantity trend | 5×8 | 0.15*x+0 mg/stroke per second | 0 | EXT / medium |
| 0x4DF5A | 0xCDF5A | EXT-0492 | Load impact detection speed/gear map - Negative | 5×5 | 0.01*x+0 Injected Quantity (mg/stroke) | 0 | EXT / medium |
| 0x4E372 | 0xCE372 | EXT-0490 | Charged air overheat protection map | 3×3 | 0.0001*x+0 Correction factor | 0 | EXT / medium |
| 0x51B4A | 0xD1B4A | CK-0011 | MAP/MAF switch (0 = MAF, 257/0x101 = MAP) | 1×1 | 1*x+0 switch (raw) | 0 | CK / medium |
| 0x542E2 | 0xD42E2 | CK-0037 | BIP Basic characteristic line | 1×10 | 1*x+0 Time in microseconds | 0 | CK / high |
| 0x5442E | 0xD442E | CK-0039 | BIP temperature correction | 1×10 | 0.000244*x+0 Crankshaft ° | 0 | CK / high |
| 0x5517E | 0xD517E | CK-0047 | Fuel volume correction map | 8×9 | 0.002441*x+0 IQ correction per 100K | 0 | CK / high |
| 0x5545E | 0xD545E | EXT-0478 | Measurement Blocks 190-199 values | 11×10 | 1*x+-3840 Diagnostic Value Type (ID) (-3585 = Unused) | 0 | EXT / medium |
| 0x56424 | 0xD6424 | EXT-0494 | Parallel control engine altitude correction map | 4×10 | 0.01*x+0 Correction (%) | 0 | EXT / medium |
| 0x56630 | 0xD6630 | EXT-0496 | Parallel control engine temperature correction map | 5×8 | 0.01*x+0 Correction (%) | 0 | EXT / medium |
| 0x56716 | 0xD6716 | EXT-0485 | (fakemap) | 1×10 | 1*x+0 | 0 | EXT / medium |
| 0x56892 | 0xD6892 | EXT-0483 | (fakemap) | 1×10 | 1*x+0 | 0 | EXT / medium |
| 0x56FCA | 0xD6FCA | CK-0055 | N75 duty cycle | 13×16 | -0.01*x+100 Duty cycle % | 0 | CK / high |
| 0x57C04 | 0xD7C04 | EXT-0498 | Water critical temperature basic map | 5×5 | 0.1*x+-273.1 Critical temperature (°C) | 0 | EXT / medium |
| 0x583A2 | 0xD83A2 | EXT-0500 | Engine Oil soot level map | 7×5 | 1*x+0 Engine oil soot load index | 0 | EXT / medium |
| 0x5BA24 | 0xDBA24 | EXT-0488 | Advanced thrust characteristic map | 1×25 | 0.01*x+0 Temperature corrected taget quantity (mg/stroke) | 0 | EXT / medium |

### Diagnostics (17)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x530CC | 0xD30CC | CK-0015 | VCDS Diagnostic IQ Limit 1 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x530DC | 0xD30DC | CK-0017 | VCDS Diagnostic MAP Limit 1 | 1×1 | 1*x+0 | 0 | CK / high |
| 0x530E0 | 0xD30E0 | CK-0018 | VCDS Diagnostic MAP Limit 2 | 1×1 | 1*x+0 | 0 | CK / high |
| 0x530F8 | 0xD30F8 | CK-0019 | VCDS Diagnostic IQ Limit 2 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x53100 | 0xD3100 | CK-0020 | VCDS Diagnostic IQ Limit 3 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x53108 | 0xD3108 | CK-0021 | VCDS Diagnostic MAP Limit 3 | 1×1 | 1*x+0 | 0 | CK / high |
| 0x5312C | 0xD312C | CK-0023 | VCDS Diagnostic IQ Limit 4 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x53138 | 0xD3138 | CK-0024 | VCDS Diagnostic IQ Limit 5 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x5313C | 0xD313C | CK-0025 | VCDS Diagnostic IQ Limit 6 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x53150 | 0xD3150 | CK-0026 | VCDS Diagnostic IQ Limit 7 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x5317C | 0xD317C | CK-0027 | VCDS Diagnostic Torque Limit | 1×1 | 0.00390625*x+-0.203125 | 0 | CK / high |
| 0x53184 | 0xD3184 | CK-0028 | VCDS Diagnostic IQ Limit 8 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x5319C | 0xD319C | CK-0029 | VCDS Diagnostic IQ Limit 9 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x531A4 | 0xD31A4 | CK-0030 | VCDS Diagnostic IQ Limit 10 | 1×1 | 0.00390625*x+-0.15234375 | 0 | CK / high |
| 0x5346C | 0xD346C | CK-0031 | VCDS Diagnostic Torque Display offset | 1×1 | 1*x+0 | 0 | CK / high |
| 0x53484 | 0xD3484 | CK-0033 | VCDS Diagnostic MAP Display offset | 1×1 | 1*x+0 | 0 | CK / high |
| 0x534CC | 0xD34CC | CK-0034 | VCDS Diagnostic IQ Display offset | 1×1 | 1*x+0 | 0 | CK / high |

### EGR (20)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x4D96A | 0xCD96A | EXT-0334 | Altitude dependent - EGR setpoint characteristic map (arwPSKORKL) | 1×6 | 0.1*x+0 Air quantity (mg/stroke) | 0 | EXT / medium |
| 0x55562 | 0xD5562 | EXT-0332 | Airmass backup values map (arwLMVGWKF) | 8×8 | 0.1*x+0 Airmass (mg/stroke) | 0 | EXT / medium |
| 0x55624 | 0xD5624 | CK-0049 | EGR 01 | 13×16 | 0.1*x+0 Mass Air Flow (mg/stroke) | 0 | CK / high |
| 0x5583A | 0xD583A | EXT-0344 | EGR Basic-Setpoint map (VP44) | 2×2 | 0.1*x+0 Target air quantity (mg/stroke air) | 0 | EXT / medium |
| 0x5584E | 0xD584E | EXT-0366 | Pressure - EGR Setpoint height correction (arwPAKORKL) | 1×4 | 0.1*x+0 mg/stroke air | 0 | EXT / medium |
| 0x55940 | 0xD5940 | EXT-0360 | EGR temperature map | 6×5 | 1*x+0 Mass airflow correction | 0 | EXT / medium |
| 0x559FE | 0xD59FE | EXT-0348 | EGR Engine temp correction - Target-value map (VP44) | 2×2 | 0.1*x+0 Target air quantity (mg/stroke air) | 0 | EXT / medium |
| 0x55DFC | 0xD5DFC | EXT-0350 | EGR overrun shutdown upper treshold curve (arwREGSBN) | 1×5 | 1*x+0 Engine speed (rpm) | 0 | EXT / medium |
| 0x55E32 | 0xD5E32 | EXT-0356 | EGR shutdown treshold - lower hysteresis | 1×20 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x55E86 | 0xD5E86 | EXT-0358 | EGR shutdown treshold - upper hysteresis | 1×20 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x56050 | 0xD6050 | EXT-0336 | EGR Air linearization map (arwLMBLIKL) | 1×13 | 0.1*x+0 Air flow (kg/h) | 0 | EXT / medium |
| 0x560FA | 0xD60FA | EXT-0330 | EGR control small-quantity on characteristic line (arwREG1KL) | 1×10 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x5613E | 0xD613E | EXT-0354 | EGR PWM Basic Map (arwSTTVKF) | 10×10 | 0.01*x+0 EGR PWM (%) | 0 | EXT / medium |
| 0x562FE | 0xD62FE | EXT-0364 | Parallel control air quantity correction curve (arwMLTVKL) | 1×5 | 0.01*x+0 Pulse duty factor (%) | 0 | EXT / medium |
| 0x56318 | 0xD6318 | EXT-0342 | EGR Basic-Control for actuator 2 map | 2×2 | 0.01*x+0 Actuator Duty cycle (%) | 0 | EXT / medium |
| 0x56484 | 0xD6484 | EXT-0346 | EGR Engine temp correction - map | 2×2 | 0.01*x+0 Correction factor (%) | 0 | EXT / medium |
| 0x56550 | 0xD6550 | EXT-0352 | EGR Pressure correction map | 2×2 | 0.01*x+0 Correction (%) | 0 | EXT / medium |
| 0x566EA | 0xD66EA | EXT-0338 | EGR aroREG_1 - Linearization map 1 | 2×2 | 0.01*x+0 Manipulated variable (%) | 0 | EXT / medium |
| 0x56866 | 0xD6866 | EXT-0340 | EGR aroREG_1 - Linearization map 2 | 2×2 | 0.01*x+0 Maniputated variable (%) | 0 | EXT / medium |
| 0x57E66 | 0xD7E66 | EXT-0362 | Map- EGR cooler bypass switch-on line (arwERGnEin) | 1×8 | 0.1*x+0 Air (mg/stroke) | 0 | EXT / medium |

### Fuel quantity (53)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x4C03A | 0xCC03A | EXT-0188 | Engine temp dependent - Starter motor after-time disengagement engine speed characteristic map (mrwSTNO_KL) | 1×5 | 1*x+0 Engine speed (rpm) | 0 | EXT / medium |
| 0x4C052 | 0xCC052 | EXT-0190 | Engine temp dependent - Starter motor disengagement engine speed characteristic map (mrwSTNB_KL) | 1×5 | 1*x+0 Engine speed (rpm) | 0 | EXT / medium |
| 0x4C074 | 0xCC074 | EXT-0184 | Delay - Starting IQ after startup (mrwSTMFRKL) | 1×10 | 0.01*x+0 Time (s) | 0 | EXT / medium |
| 0x4C09C | 0xCC09C | EXT-0206 | Pedal position linearization map (mrwADR_KL) | 1×8 | 1*x+0 Engine speed (rpm) | 0 | EXT / medium |
| 0x4C406 | 0xCC406 | EXT-0218 | mrw Map - AG4 Transmission downshift map (mrwM_ER_KF) | 10×10 | 0.01*x+0 IQ (mg/stroke) | 0 | EXT / medium |
| 0x4C4FE | 0xCC4FE | EXT-0220 | mrw Map - AG4 Transmission upshift map (mrwM_EH_KF) | 10×10 | 0.01*x+0 IQ (mg/stroke) | 0 | EXT / medium |
| 0x4C5E0 | 0xCC5E0 | EXT-0158 | Starting torque quantity characterization (mrwANFAHKL) | 1×11 | 0.01*x+0 Air flow (mg/stroke) | 0 | EXT / medium |
| 0x4C636 | 0xCC636 | CK-0001 | Inverse driver wish | 16×12 | 0.01*x+0 Throttle  position | 0 | CK / high |
| 0x4C8FE | 0xCC8FE | CK-0002 | Driver wish | 8×16 | 0.01*x+0 Requested IQ (mg) | 0 | CK / low |
| 0x4CB38 | 0xCCB38 | CK-0003 | Start IQ (1) | 9×8 | 0.01*x+0 Requested IQ (mg) | 0 | CK / low |
| 0x4CC1A | 0xCCC1A | CK-0004 | Start IQ (2) | 9×8 | 0.01*x+0 Requested IQ (mg) | 0 | CK / low |
| 0x4CCDA | 0xCCCDA | CK-0005 | Idle RPM (1) | 1×2 | 1*x+0 Target engine speed | 0 | CK / high |
| 0x4CCFC | 0xCCCFC | EXT-0142 | Limiter Pre injection ramp-slope by water temperature (mrwVEBsLKL) | 1×3 | 0.5*x+0 limit (mg/stroke per second) | 0 | EXT / medium |
| 0x4D03C | 0xCD03C | EXT-0216 | ASG-ECO Mode torque limiter (mrwBDB2_KL) | 1×12 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x4D064 | 0xCD064 | EXT-0156 | Speed dependent - Quantity limit treshold with active VE (mrwBMVE_KL) | 1×6 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x4D0BC | 0xCD0BC | EXT-0150 | Limiter Smoke map selector (mrwBRA_KL) | 1×3 | 0.00390625*x+0 Selected map | 0 | EXT / medium |
| 0x4D5F8 | 0xCD5F8 | EXT-0182 | Deactivation of drag torque limitation due to red thrust monitor (mrwRSch_KL) | 1×2 | 0.0001*x+0 Deactivation | 0 | EXT / medium |
| 0x4D7B4 | 0xCD7B4 | CK-0009 | IQ by MAP limiter | 10×16 | 0.01*x+0 Maximum IQ (mg) | 0 | CK / high |
| 0x4D986 | 0xCD986 | EXT-0226 | Altitude dependent - Smoke turbo boost limit positive ramp (mrwTSADpKL) ? | 1×6 | 0.5*x+0 Limit (mg/stroke/s) | 0 | EXT / medium |
| 0x4D9A4 | 0xCD9A4 | EXT-0228 | IAT dependent - Smoke/Boost correction (mrwTSTLKL) | 1×7 | 0.0001*x+0 Value | 0 | EXT / medium |
| 0x4D9CE | 0xCD9CE | EXT-0204 | Oil temperature overheat protection map (mrwBOEL_KF) | 5×5 | 0.0001*x+0 Correction | 0 | EXT / medium |
| 0x4DAC6 | 0xCDAC6 | EXT-0166 | Altitude dependent speed correction map (mrwBATM_KF) | 5×5 | 0.0001*x+0 Correction | 0 | EXT / medium |
| 0x4DC52 | 0xCDC52 | EXT-0210 | Speed dependent - IQ limit in case of error (mrwBEM_KL) | 1×6 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x4DC8E | 0xCDC8E | EXT-0154 | mrw Map -  Injected Fuel Volume Correction at 100°C (mrwKTB_KF) | 10×10 | 0.01*x+0 IQ correction (mg/st) | 0 | EXT / medium |
| 0x4DE4E | 0xCDE4E | EXT-0198 | Map- ARD shaper gradient bandwidth negative trend - positive offset (mrwFNoO_KL) | 1×8 | 0.01*x+0 Injected Quantity (mg/stroke) | 0 | EXT / medium |
| 0x4DE72 | 0xCDE72 | EXT-0196 | Map- ARD shaper gradient bandwidth negative trend - negative offset (mrwFNoU_KL) | 1×8 | 0.01*x+0 Injected Quantity (mg/stroke) | 0 | EXT / medium |
| 0x4DE96 | 0xCDE96 | EXT-0202 | Map- ARD shaper gradient bandwidth positive trend - positive offset (mrwFPoO_KL) | 1×8 | 0.01*x+0 Injected Quantity (mg/stroke) | 0 | EXT / medium |
| 0x4DEBA | 0xCDEBA | EXT-0200 | Map- ARD shaper gradient bandwidth positive trend - negative offset (mrwFPoU_KL) | 1×8 | 0.01*x+0 Injected Quantity (mg/stroke) | 0 | EXT / medium |
| 0x4DED6 | 0xCDED6 | EXT-0176 | ARD drivers wish limiter line (mrwFFBgrKL) | 1×4 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x4DEEC | 0xCDEEC | EXT-0172 | ARD Disturbance controller - Standard operation lower limit (mrwARDSuKL) | 1×5 | 0.01*x+0 Amount of intervention (mg/stroke) | 0 | EXT / medium |
| 0x4DF04 | 0xCDF04 | EXT-0174 | ARD Disturbance controller - Standard operation upper limit (mrwARDSoKL) | 1×5 | 0.01*x+0 Amount of intervention (mg/stroke) | 0 | EXT / medium |
| 0x4DF1C | 0xCDF1C | EXT-0168 | ARD Disturbance controller - Load impact detected lower limit (mrwARDDuKL) | 1×5 | 0.01*x+0 Amount of intervention (mg/stroke) | 0 | EXT / medium |
| 0x4DF34 | 0xCDF34 | EXT-0170 | ARD Disturbance controller - Load impact detected upper limit (mrwARDDoKL) | 1×5 | 0.01*x+0 Amount of intervention (mg/stroke) | 0 | EXT / medium |
| 0x4DFBC | 0xCDFBC | EXT-0214 | Torque moment driving behavior map (mrwFGFVHKF) | 8×12 | 0.01*x+0 Torque (nm) | 0 | EXT / medium |
| 0x4E08C | 0xCE08C | EXT-0180 | Conversion filter characteristic map (mrwFVHFIKL) | 1×6 | 3.0517578e-05*x+0 - | 0 | EXT / medium |
| 0x4E0AA | 0xCE0AA | EXT-0144 | Water temp dependent - Maximum deviation factor b/w internal/external transmission (mrwFVHGDKL) | 1×7 | 0.0001*x+0 Deviation | 0 | EXT / medium |
| 0x4E0E8 | 0xCE0E8 | EXT-0160 | Fuel tank inlet temp overheat protection map (mrwBTT_KF) | 10×10 | 0.0001*x+0 | 0 | EXT / medium |
| 0x4E1E0 | 0xCE1E0 | EXT-0162 | Fuel Temperature overheating protection map (mrwBKT_KF) | 10×10 | 0.0001*x+0 | 0 | EXT / medium |
| 0x4E2CE | 0xCE2CE | EXT-0164 | Acceleration limitation map (mrwBdn_KF) | 5×10 | 0.01*x+0 IQ Limit (mg/stroke) | 0 | EXT / medium |
| 0x4E34A | 0xCE34A | EXT-0152 | Map - Boundary acceleration limited quantity curve (mrwBdnN_KL) | 1×10 | 0.0001*x+0 Correction factor | 0 | EXT / medium |
| 0x51C76 | 0xD1C76 | EXT-0148 | Calculation of specific consuption (for CAN) (mrwKFVB_KF) | 11×8 | 0.0002*x+0 IQ to Nm ratio (mg/stroke/Nm) | 0 | EXT / medium |
| 0x55360 | 0xD5360 | EXT-0208 | Smooth-running controler LRR limiting amount characteristic (mrwLRR_BGR) | 1×4 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x55F12 | 0xD5F12 | EXT-0224 | Altitude dependent - Smoke turbo boost limit negative ramp (mrwTSADnKL) ? | 1×6 | 0.5*x+0 Limit (mg/stroke/s) | 0 | EXT / medium |
| 0x57394 | 0xD7394 | EXT-0140 | Air conditioning torque requirement map (mrwKLMD_KF) | 4×4 | 0.1*x+0 Torque loss due to air conditioning (NM) | 0 | EXT / medium |
| 0x57448 | 0xD7448 | EXT-0194 | Generator load torque loss map (mrwDFMD_KF) | 7×7 | 0.1*x+0 Torque loss (nm) | 0 | EXT / medium |
| 0x5757C | 0xD757C | CK-0058 | Idle RPM (2) | 1×2 | 1*x+0 Target engine speed | 0 | CK / high |
| 0x575AA | 0xD75AA | EXT-0146 | Water temp dependent -  LLR-Integrator initial value characteristic line (mrwSTINILL) | 1×7 | 0.01*x+0 Value | 0 | EXT / medium |
| 0x575CE | 0xD75CE | EXT-0178 | ARD limitation offset for limiting amount (mrwABegOKL) | 1×5 | 0.01*x+0 Injected quantity offset (mg/stroke) | 0 | EXT / medium |
| 0x575E8 | 0xD75E8 | EXT-0192 | Engine temperature-dependent idle start speed curve (mrwLLW_KL) | 1×6 | 1*x+0 Engine speed (rpm) | 0 | EXT / medium |
| 0x58444 | 0xD8444 | EXT-0212 | Target idle speed map (mrwWTAD_KF) | 4×5 | 1*x+0 Target speed (rpm) | 0 | EXT / medium |
| 0x5847A | 0xD847A | EXT-0186 | Engine temp dependent - Idle speed maximum revolutions after start count curve (mrwWTUMDKL) | 1×5 | 1*x+0 Revolutions | 0 | EXT / medium |
| 0x5B66E | 0xDB66E | EXT-0222 | Boost intake manifold vacuum detection curve (mrwLDFU_KL) | 1×10 | 1*x+0 Pressure difference (mbar) | 0 | EXT / medium |
| 0x5B69A | 0xDB69A | EXT-0230 | Map - Boost intake manifold vacuum state cancellation curve (mrwLDFO_KL) | 1×10 | 1*x+0 Pressure difference (mbar) | 0 | EXT / medium |

### Glow (6)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x5801E | 0xD801E | EXT-0460 | Glowplug control - Afterglow period (gswGS_NGKL) | 1×4 | 0.01*x+0 Period (s) | 0 | EXT / medium |
| 0x5803C | 0xD803C | EXT-0466 | Pre-glow map | 5×2 | 0.01*x+0 Time (sec) | 0 | EXT / medium |
| 0x5809C | 0xD809C | EXT-0458 | Glow plugs glow control map | 6×6 | 0.01*x+0 Glow plug cycle (%) | 0 | EXT / medium |
| 0x580F0 | 0xD80F0 | EXT-0462 | Glowplug control - glow period time in area 1 (gswGS_t1KL) | 1×4 | 0.01*x+0 Period (s) | 0 | EXT / medium |
| 0x58104 | 0xD8104 | EXT-0464 | Glowplug control - Indicator glow period (gswGAZ_KL) | 1×4 | 0.01*x+0 Period (s) | 0 | EXT / medium |
| 0x58116 | 0xD8116 | EXT-0456 | Glow intermediate glowing state time line (gswGS_T1ZG) | 1×3 | 0.01*x+0 Wait time (s) | 0 | EXT / medium |

### Injection & pump (53)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x5430E | 0xD430E | EXT-0264 | Fuel temperature correction curve (zmwMKorKL) | 1×10 | 0.1*x+0 Corrected fuel Temperature (°C) | 0 | EXT / medium |
| 0x54376 | 0xD4376 | CK-0038 | BIP SOI Correction Map (zmwBPKorKF) | 8×10 | 0.00390625*x+0 BIP calculation | 0 | CK / high |
| 0x54454 | 0xD4454 | EXT-0320 | Twisted camshaft torsion correction angle map (zmwNWkoKL) | 1×7 | 0.0234375*x+0 Correction (°) | 0 | EXT / medium |
| 0x54492 | 0xD4492 | CK-0040 | Injector duration 00 | 10×10 | 0.023438*x+0 Duration (crankshaft degrees) | 0 | CK / high |
| 0x545A0 | 0xD45A0 | CK-0041 | Injector duration 01 | 16×15 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | CK / low |
| 0x54826 | 0xD4826 | CK-0042 | Injector duration 02 | 16×15 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | CK / low |
| 0x54AAC | 0xD4AAC | CK-0043 | Injector duration 03 | 16×15 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | CK / low |
| 0x54D32 | 0xD4D32 | CK-0044 | Injector duration 04 | 16×15 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | CK / low |
| 0x54FA2 | 0xD4FA2 | CK-0045 | Injector duration 05 | 10×10 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | CK / high |
| 0x550D4 | 0xD50D4 | CK-0046 | Expected fuel temperature (zmwMKBT_KF) | 8×8 | 0.1*x+-273.1 Fuel temperature °C | 0 | CK / high |
| 0x5521E | 0xD521E | CK-0048 | Selector for injector duration | 1×6 | 0.00390625*x+0 Map index | 0 | CK / high |
| 0x5523A | 0xD523A | EXT-0262 | BIP Start-up max Battery voltage dependent line (zmwBPAnIKL) | 1×6 | 0.0332942326*x+0 Maximum Amps driveable by Injector (A) | 0 | EXT / medium |
| 0x55314 | 0xD5314 | EXT-0308 | Map - Minimum IQ control lower treshold (zmwMEmi0KL) | 1×10 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x55340 | 0xD5340 | EXT-0310 | Map - Minimum IQ control upper treshold (zmwMEmi1KL) | 1×10 | 0.01*x+0 Injected quantity (mg/stroke) | 0 | EXT / medium |
| 0x58570 | 0xD8570 | EXT-0296 | Injection dynamic advance map 00 | 14×16 | 0.023437*x+-78 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x58730 | 0xD8730 | EXT-0298 | Injection dynamic advance map 01 | 14×16 | 0.023437*x+-78 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x588F0 | 0xD88F0 | EXT-0300 | Injection dynamic advance map 02 | 14×16 | 0.023437*x+-78 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x58AB0 | 0xD8AB0 | EXT-0302 | Injection dynamic advance map 03 | 14×16 | 0.023437*x+-78 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x58C70 | 0xD8C70 | EXT-0304 | Injection dynamic advance map 04 | 14×16 | 0.023437*x+-78 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x58E3E | 0xD8E3E | EXT-0306 | Injector dynamic advance selector map (fnwSWDY_KL) | 1×5 | 0.00390625*x+0 Dynamic advance map selected | 0 | EXT / medium |
| 0x58E48 | 0xD8E48 | CK-0059 | Start of injection (SOI) -20 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x59008 | 0xD9008 | CK-0060 | Start of injection (SOI) -10 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x591C8 | 0xD91C8 | CK-0061 | Start of injection (SOI) 0 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x59388 | 0xD9388 | CK-0062 | Start of injection (SOI) 10 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x59548 | 0xD9548 | CK-0063 | Start of injection (SOI) 20 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x59708 | 0xD9708 | CK-0064 | Start of injection (SOI) 30 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x598C8 | 0xD98C8 | CK-0065 | Start of injection (SOI) 45 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x59A88 | 0xD9A88 | CK-0066 | Start of injection (SOI) 60 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x59C48 | 0xD9C48 | CK-0067 | Start of injection (SOI) 76 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x59E08 | 0xD9E08 | CK-0068 | Start of injection (SOI) 89 °C | 14×16 | -0.023437*x+78 Start position (degrees BTDC) | 0 | CK / high |
| 0x59FE0 | 0xD9FE0 | EXT-0314 | Selector for start of injection map (fnwSWGK_KL) | 1×10 | 0.00390625*x+0 Selected Map | 0 | EXT / medium |
| 0x59FF4 | 0xD9FF4 | EXT-0284 | Injection correction map (Height) 00 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x5A1B4 | 0xDA1B4 | EXT-0286 | Injection correction map (Height) 01 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x5A374 | 0xDA374 | EXT-0288 | Injection correction map (Height) 02 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x5A534 | 0xDA534 | EXT-0290 | Injection correction map (Height) 03 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x5A6F4 | 0xDA6F4 | EXT-0292 | Injection correction map (Height) 04 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x5A8B4 | 0xDA8B4 | EXT-0294 | Injection correction map (Height) 05 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x5AA84 | 0xDAA84 | EXT-0260 | Altitude dependent - SOI Pressure correction map selector (fnwSWAD_KL) | 1×6 | 0.00390625*x+0 fnwSWADxKR map | 0 | EXT / medium |
| 0x5AA90 | 0xDAA90 | EXT-0274 | Injection correction map (Air Temperature) 00 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x5AC50 | 0xDAC50 | EXT-0276 | Injection correction map (Air Temperature) 01 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x5AE10 | 0xDAE10 | EXT-0278 | Injection correction map (Air Temperature) 02 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x5AFD0 | 0xDAFD0 | EXT-0280 | Injection correction map (Air Temperature) 03 | 14×16 | 0.023437*x+0 Duration (crankshaft degrees) | 0 | EXT / medium |
| 0x5B19C | 0xDB19C | EXT-0282 | Injection correction map (Air temperature) selector (fnwSWLT_KL) | 1×4 | 0.00390625*x+0 Selected map | 0 | EXT / medium |
| 0x5B1A4 | 0xDB1A4 | EXT-0266 | Injection advance at start map 00 | 10×6 | 0.0234375*x+-78 Crankshaft degrees (°) | 0 | EXT / medium |
| 0x5B21C | 0xDB21C | EXT-0268 | Injection advance at start map 01 | 10×6 | 0.0234375*x+-78 Crankshaft degrees (°) | 0 | EXT / medium |
| 0x5B294 | 0xDB294 | EXT-0270 | Injection advance at start map 02 | 10×6 | 0.0234375*x+-78 Crankshaft degrees (°) | 0 | EXT / medium |
| 0x5B30C | 0xDB30C | EXT-0272 | Injection advance at start map 03 | 10×6 | 0.0234375*x+-78 Crankshaft degrees (°) | 0 | EXT / medium |
| 0x5B390 | 0xDB390 | EXT-0312 | Pressure - Injection advance at start map selector (fnwSWST_KL) | 1×4 | 0.00390625*x+0 Selected map | 0 | EXT / medium |
| 0x5B3D2 | 0xDB3D2 | CK-0069 | SOI limiter (temperature) | 11×14 | -0.023437*x+78 SOI limit (degrees) | 0 | CK / high |
| 0x5B52E | 0xDB52E | EXT-0316 | Start of delivery ATM pressure correction map (fnwSWSN_KF) | 8×8 | 0.0234375*x+0 Crankshaft Degrees | 0 | EXT / medium |
| 0x5B5D6 | 0xDB5D6 | EXT-0318 | Start of delivery turn swell map 00 (fnwUMDR_KF / fnwUMRMEKF) | 8×8 | 1*x+0 Number of engine rotations | 0 | EXT / medium |
| 0x5BA86 | 0xDBA86 | EXT-0324 | Overboost debouncing limit (zmwVETSuKF) | 10×10 | 10*x+0 Turbo debouncing time (ms) | 0 | EXT / medium |
| 0x5BB7E | 0xDBB7E | EXT-0322 | Limit of overboost protection (zmwVEPLSKF) | 10×10 | 1*x+0 Pressure limit (mbar) | 0 | EXT / medium |

### Limits (6)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x4C0BC | 0xCC0BC | EXT-0326 | Torque limiter - Min map | 2×2 | 0.01*x+0 Torque limit (mg/stroke) | 0 | EXT / medium |
| 0x4C3CE | 0xCC3CE | EXT-0328 | Torque limiter - Min map PI | 2×2 | 0.01*x+0 Torque limit (mg/stroke) | 0 | EXT / medium |
| 0x4CF82 | 0xCCF82 | CK-0006 | Torque limiter | 21×3 | 0.01*x+0 Maximum IQ (mg) | 0 | CK / low |
| 0x4D0C2 | 0xCD0C2 | CK-0007 | Smoke limiter | 13×16 | 0.01*x+0 Maximum IQ (mg) | 0 | CK / high |
| 0x51D74 | 0xD1D74 | CK-0013 | Left Foot Brake Switch (1 = ON (default), 0 = OFF) | 1×1 | 1*x+0 | 0 | CK / high |
| 0x540F6 | 0xD40F6 | CK-0036 | SVRL (Single Value Rev Limiter ) | 1×1 | 1*x+0 | 0 | CK / high |

### Other (3)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x4E45E | 0xCE45E | EXT-0470 | Gate array response (edwGAR_KL) | 1×2 | 1*x+0 response | 0 | EXT / medium |
| 0x5826C | 0xD826C | EXT-0472 | Motor mount contol duty cycle (mlwTW_KF) | 5×11 | 1*x+0 Duty cycle (%) | 0 | EXT / medium |
| 0x58302 | 0xD8302 | EXT-0474 | Engine Oil thermal load map (siwOEL_tKF) | 8×8 | 1*x+0 Engine Oil thermal load index (counts into variable oil change interval) | 0 | EXT / medium |

### Sensors (28)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x4D638 | 0xCD638 | CK-0008 | MAF airmass correction by temperature | 10×16 | 0.1*x+0 Corrected Airflow (mg/stroke) | 0 | CK / high |
| 0x4E4D2 | 0xCE4D2 | EXT-0384 | Atmospheric pressure linearization map (anwBRE_KL) | 1×2 | 1*x+0 Atmospheric pressure (mBar) | 0 | EXT / medium |
| 0x4E4DE | 0xCE4DE | CK-0010 | MAP linearization | 1×2 | 1*x+0 | 0 | CK / high |
| 0x4E4F2 | 0xCE4F2 | EXT-0404 | Speed dependent - Ratiometric processing memory factor HFM5 line (anwGFH51KL) | 1×6 | 3.0517578e-05*x+0 - | 0 | EXT / medium |
| 0x4E506 | 0xCE506 | EXT-0406 | Voltage linearization map - battery (not active) (anwUBAT_KL) | 1×2 | 1*x+0 Linearized value | 0 | EXT / medium |
| 0x4E512 | 0xCE512 | EXT-0408 | Voltage linearization map - reference (not active) (anwREF_KL) | 1×2 | 1*x+0 Linearized value | 0 | EXT / medium |
| 0x4E51E | 0xCE51E | EXT-0386 | Brake light switch linearization map (anwBRE_KL) | 1×2 | 1*x+0 Linearization (not active) | 0 | EXT / medium |
| 0x4E52E | 0xCE52E | EXT-0402 | PGS linearization (not active) (anwPGS_KL) | 1×4 | 0.01*x+0 % | 0 | EXT / medium |
| 0x4E556 | 0xCE556 | EXT-0382 | Analog/digital converter linearization map (anwTAD_KL) | 1×2 | 1*x+0 Linearization (not active) | 0 | EXT / medium |
| 0x4E562 | 0xCE562 | EXT-0368 | Refrigerant pressure linearization map (anwKMD_KL) | 1×2 | 0.002*x+0 Refrigerant pressure (Bar) | 0 | EXT / medium |
| 0x530D8 | 0xD30D8 | CK-0016 | VCDS Diagnostic MAF Limit 1 | 1×1 | 0.025*x+-1.225 | 0 | CK / high |
| 0x5310C | 0xD310C | CK-0022 | VCDS Diagnostic MAF Limit 2 | 1×1 | 0.025*x+-1.225 | 0 | CK / high |
| 0x53478 | 0xD3478 | CK-0032 | VCDS Diagnostic MAF Display offset | 1×1 | 1*x+0 | 0 | CK / high |
| 0x53FA0 | 0xD3FA0 | CK-0035 | MAF linearization | 1×32 | 1*x+0 | 0 | CK / high |
| 0x553FC | 0xD53FC | EXT-0372 | Water temperature compensation map (anwWTFkoKF) | 4×6 | 0.1*x+0 Compensation (°C) | 0 | EXT / medium |
| 0x55EC6 | 0xD5EC6 | EXT-0376 | Delay - EGR start time after startup (anwANSTWKL) | 1×10 | 0.01*x+0 Time (s) | 0 | EXT / medium |
| 0x574F4 | 0xD74F4 | CK-0057 | MAF correction by temperature 00 | 8×8 | 0.01*x+0 Limit | 0 | CK / high |
| 0x5B6C2 | 0xDB6C2 | EXT-0396 | Oil temperature sensor linearization map (anwOTF_KL) | 1×2 | 0.1*x+-273.1 Oil Temperature (°C) | 0 | EXT / medium |
| 0x5B730 | 0xDB730 | EXT-0400 | Oil temperature subst. value curve (anwO_VBtKL) | 1×5 | 0.1*x+0 Oil temperature substitute added value (°C) | 0 | EXT / medium |
| 0x5B748 | 0xDB748 | EXT-0398 | Oil temperature subst. value curve (anwO_LUrKL) | 1×5 | 0.1*x+0 Oil temperature substitute added value (°C) | 0 | EXT / medium |
| 0x5B77A | 0xDB77A | EXT-0370 | Cylinder head water temperature sensor linearization (anwWTF_KL) | 1×18 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x5B7E2 | 0xDB7E2 | EXT-0388 | Air temperature sensor linearization (anwLTF_KL) | 1×18 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x5B84A | 0xDB84A | EXT-0378 | Fuel temperature sensor linearization (anwKTF_KL) | 1×18 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x5B8B2 | 0xDB8B2 | EXT-0394 | Intake manifold temperature sensor linearization (anwSTF_KL) | 1×18 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x5B90C | 0xDB90C | EXT-0374 | Water temperature sensor linearization map | 1×25 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x5B956 | 0xDB956 | EXT-0392 | Heating linearization map (anwHZA_KL) | 1×10 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x5B9A0 | 0xDB9A0 | EXT-0380 | Ambient temperature sensor linearization map | 1×25 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |
| 0x5B9E2 | 0xDB9E2 | EXT-0390 | Digital/analog Temperature correction map (anwUTF_KL) | 1×6 | 0.1*x+-273.1 Temperature (°C) | 0 | EXT / medium |

### Transmission (2)

| File addr | CPU addr | ID | Map | Cols×Rows | Scale | Refs | Src/conf |
|---|---|---|---|---|---|---|---|
| 0x4D5BE | 0xCD5BE | EXT-0410 | CVT Transmission drag torque limitation map | 5×5 | 0.0001*x+0 Correction | 0 | EXT / medium |
| 0x4E472 | 0xCE472 | EXT-0412 | Kienzle tachograph route factor characteristic curve (fgwSF_KL) | 1×6 | 1*x+0 Imp/m | 0 | EXT / medium |

## Reference-only material

- `maps_reference_erased_bank.csv` — 252 reference maps for the erased CK codeblock 1 bank.
- `maps_reference_global_unverified.csv` — 2 reference `[flashbank]` maps not valid at their CK addresses.
- `maps_reference_rejected.csv` — 12 rejected reference active-bank entries.

