# Flash-readiness audit — finalized 1037361891 v2

## Audited file

- `bmw_bosch_edc16c31_hardcut_popcorn_5000_v2_flames.bin`
- Size: 2,097,152 bytes
- SHA-256: `5989695f868e33590e9e66f5b28232a0d999d1b4ef0e79cd6bb4c1dd7bfeda6c`
- Embedded EDC16 additive checksum: `0x89565437` at `0xFFBF8` — verifies.
- This is the supplied `1037361891_O_09VAC3.bin` reference with only the four
  checksum bytes changed. Reference SHA-256:
  `e93069882a08b5d4a1286740eb7c1cc9f830b5d06e8a91bf4c98e28496b5b2c4`.
- Definitions: the supplied `1037361891_O_09VAC3.json` (52 maps). The JSON does
  not list SVRL or the five 21x1 torque limiters; those were read directly at
  the known addresses from the original EdcMasterHP screenshot.

**Static result:** file structure, map axes, and embedded checksum check out.
This is not proof that the ECU will accept or run it, and it is not a
flash/boot test.

## RPM limiting in the normal operating path

| Function | Location | Final value / behaviour | Conclusion below 5,000 |
|---|---|---|---|
| SVRL rev limit | `0xE8200` | **5000 rpm** (`0x1388`) | This is the intended cut |
| Torque Limiter Main | `0xE7CA6`, axis `0xE7C7C` | 5400 raw (540.0 Nm) through axis **4999 rpm**, 0 at 5000 | No early taper; 5000 is the first zero point |
| Torque limiters | `0xE8262`, `0xE830E`, `0xE838E` | 5400 raw through 4999, 0 at 5000 | No early taper |
| Stationary/neutral torque limiter | `0xE82B8`, axis `0xE828E` | 5400 raw from 3000 through 4999, 0 at 5000; low-rpm 2500 point is 3800 raw | No neutral cap near 5000; it was extended past the stock stationary taper |
| Gear limiter | `0xEB2FC` | 5500 raw (550.0 Nm) at all axis points | Not limiting |
| Driver wish, both maps | `0xE0206`, `0xE037E` | 5500 raw (550.0 Nm) at 100% pedal through 5000 | Above the 540 Nm torque ceiling |
| Turbo boost limits | `0xF9406` etc. | boost/pressure limits, not an RPM cutoff | Not a speed limiter by table function |
| Turbo boost single limit SVBL | `0xF961E` | 2600 mbar | Not an RPM cutoff |

**No normal-mode hard RPM ceiling below 5,000 rpm was found.** The main and
other non-limp torque limiters are held at 5400 raw through 4,999 rpm, the
stationary limiter is also raised to that plateau, and SVRL is exactly 5000.
The first deliberate zero in the normal torque path is at **5000 rpm**.

### Important: actual cut is still 5000 rpm

The reference still has **SVRL = 5000**, torque limiters = 0 at **5000**, and
Nm→IQ zero row at **5005** with a 70 mg row at **5001**. Thus the 5001 and
5005 rows, and the −27° SOI row at 5001, are **after** the active 5000 rpm
cut. They are stored in the maps but are not normally used. If those rows are
intended to be active, SVRL and the torque-limit axis would also need raising;
that is not in the supplied reference and was not added to this audited file.

## Conditional limiters that can act before 5,000 rpm

The JSON labels these as Limp or temperature-dependent tables. Their activation
logic is not in the JSON; they cannot be ruled in or out by map contents alone.

### 1. Torque Limiter Limp maps with early zero/high-RPM reductions

These are raw values; torque factor 0.1 Nm. The maps are labelled **Torque
Limiter Limp** by the supplied definitions.

| Map address | Axis RPM -> torque raw (Nm) | Risk if active |
|---|---|---|
| `0xE349E` | 4000→3100 (310 Nm), 4400→2500 (250 Nm), 5000→0 | Softens torque well before 5000; zero only at 5000 |
| `0xE34C8` | 4000→2200 (220 Nm), 4400→0, 5000→0 | Reaches zero near **4400 rpm** — would cap below 5000 if active |
| `0xE34F2` | 4000→500 (50 Nm), 4400→0, 5000→0 | Reaches zero near **4400 rpm** — would cap below 5000 if active |
| `0xEB1D6` | 4000→500 (50 Nm), 4400→0, 5000→0 | Same early-zero shape as `0xE34F2` |

The other Limp entries (`0xEB1AC`, `0xEB200`, `0xEB22A`, `0xEB254`, `0xEB27E`,
`0xEB2A8`, `0xEB2D2`) are 5500 raw throughout, i.e. above the 540 Nm normal
limit, and do not restrict.

These are **not** normal-mode rev limiters in the map naming. If the ECU is
healthy and no limp condition is active they should not participate. If any
limp flag/condition is active, `0xE34C8` / `0xE34F2` / `0xEB1D6` would create
the early cutoff you are asking about. The JSON alone cannot confirm the
enabling state or whether a DTC/limp mask is present.

### 2. IQ Limit by Fuel Temp. — `0xF5028`

Rows are RPM (raw), columns are fuel temperature (AxisX offset −273.1, factor
0.1, so the columns are **20, 60, 80, 85, 90 °C**). Values are IQ in
mm3/stroke with factor 0.01.

| RPM | 20°C | 60°C | 80°C | 85°C | 90°C |
|---:|---:|---:|---:|---:|---:|
| 1000 | 40.00 | 35.00 | 35.00 | 35.00 | 35.00 |
| 1500 | 54.00 | 48.00 | 46.00 | 42.00 | 42.00 |
| 2000 | 57.00 | 50.00 | 46.00 | 41.00 | 35.00 |
| 3000 | 59.00 | 50.00 | 40.00 | 28.00 | 15.00 |
| 3500 | 55.00 | 44.00 | 25.00 | 5.00 | 0.00 |
| **4000+** | 53.00 | 40.00 | 10.00 | **0.00** | **0.00** |

At **85°C or above** this table is zero from 4000 rpm upward, which would stop
injection well before the 5000 rpm hardcut. At 80°C it caps to 10 mm3/stroke at
4000+, and even at 60°C it is capped at 40 mm3/stroke above 4000 — enough to
weaken or hold RPM under load. This is an actual normal-map fuel ceiling, not
a limp map, and is the most important conditional limit to check in live data.

### 3. Other temperature/torque corrections

- `0xFCF48` Rail Limit by Temperature: at high fuel temperature and high RPM
  the rail-pressure ceiling drops as low as 6000 raw = 600.0 bar (90°C, 4000+
  rpm). This reduces fuel delivery/torque but is not a direct RPM zero.
- The rail/temperature and atmospheric correction maps are torque/fuel
  enablers, not separate speed cuts.
- The four Lambda maps and five N75 maps modified in the supplied reference
  are aftercut/control changes; they do not create a lower RPM limiter by name.

## Bottom line

- **Static file checks:** checksum valid; reference match exact apart from the
  corrected checksum; no malformed axes found in the audited maps.
- **Normal-mode RPM cut:** **5,000 rpm**, not lower. No normal torque limiter
  or gear limiter was found that zeroes below 5,000.
- **Do not treat the file as safe to flash without checking:**
  1. The reference cut is still **5000**, so 5001/5005 and the −27° row are
     unreachable unless SVRL/torque limiters are raised.
  2. Limp torque limiters with zero torque at **4400 rpm** (`0xE34C8`,
     `0xE34F2`, `0xEB1D6`) can spoil the limiter if a limp condition is active.
  3. `0xF5028` IQ Limit by Fuel Temp. can zero fuel at **4000 rpm** at
     85–90°C fuel temperature, or cap IQ significantly at lower temperatures.
- **Live verification still required:** read fuel temperature, SVRL status,
  active torque-limit/limp status, rail pressure, boost, SOI and EGT on a
  bench or dyno before any road/hard-limiter use. The reference is still a
  sparse map container/edited map file; only an actual flash-tool verify and
  ECU boot test can confirm flashability.

