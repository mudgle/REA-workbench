# Multimap inputs from the X-ray

The multimap tab builds its trigger pickers from the same per-image analysis as
the X-ray tab. No file is uploaded; all addresses come from the open image.

## Input roles

The picker is deliberately role-specific:

- **Trigger 1 / Trigger 2** list only detected switch flags:
  Clutch pedal, Brake pedal, Cruise stalk flags, and the A/C switch input
  (`dimKLI`). Numeric measurements are not offered as bit triggers.
- **Brake + accelerator mode** lists only detected switch flags for the brake
  input and only the Accelerator pedal for the threshold input.
- **Manual override** fields remain available for bench use. If an address is
  not one of the detected switch flags (or the throttle is not the detected
  accelerator), installation asks for explicit confirmation.

Each option shows where it came from:

| Label in picker | Meaning |
|---|---|
| `exact report` | fingerprint-matched reference inventory |
| `derived Bosch label` | label joined from this image's message map |
| `verified signature` | validated generic signature (clutch/brake/glow/rev) |
| `derived Bosch label dimKLI` | Bosch message-catalogue A/C switch input |

## Polarity and bench notes

The supplied DF report defines the clutch and brake RAM values as byte flags
where **nonzero means pressed**. The accelerator is a numeric signal at
0.01 % per bit, with `10000` meaning 100 %.

Cruise-stalk flags are described by the reports only as byte tests. The exact
reference rows provide their RAM addresses, but the reports do not establish a
bench-verified active level for every SW. Treat their polarity as needing a
bench check.

The A/C switch input is the Bosch `dimKLI` label (`A/C switch input`, raw /
status). It is derived from the image's message map and is available on about
550 of the 601 binary files in the local corpus. The reports do not document
its active polarity, so it should be treated as **bench-test only** until
verified on the car.

## Gauge mode

The second picker changes meaning by mode:

- In **normal gauge mode** the second input is the map-step input. Per the
  installed-stub notes, gauge cycling still reads the fixed CANCEL input, not
  the second picker. Choosing A/C as input 2 therefore does not make the gauge
  follow A/C; use **No gauge toggle** if no separate CANCEL flag is available.
- In **encoded SET mode** the second picker is the CANCEL flag, and the gauge
  toggle also reads that configured address. Choosing A/C there means both map
  stepping logic and the gauge toggle follow the A/C switch.

Use the gauge-off option for an A/C-switch installation unless the particular
software has been bench-tested in gauge mode.

## Rebuilding

```bat
python suite\build.py
python tools\build_release.py
```

`build_release.py` rebuilds the suite, runs the Node and browser regression
suites when local firmware fixtures are present, then regenerates the tracked
site/full archives and the site SHA-256 file.
