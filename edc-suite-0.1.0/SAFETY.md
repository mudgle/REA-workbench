# SAFETY / LEGAL

**This tool writes ECU firmware. A wrong flash can leave a vehicle immobilised or
brick the ECU. You are responsible for what you flash.**

## Before you flash

1. Keep the original read, verified, in two places.
2. Checksums must be valid for the file's layout, or the boot verify must be
   deleted - the Checksums tab shows both.
3. Bench-test on a spare ECU whenever possible. These tools have been
   verified against real images, but only a handful of software versions have
   ever been booted.
4. Log the car after the first start: boost, IQ, lambda, EGT, fault codes.

## Limits of this tool

- Stage presets and tools are **calibration-level** starting points, not a dyno
  tune. The lambda and torque figures are estimates (ideal gas, VE 0.9, 40 C,
  linear Nm/IQ).
- Deep idle / turbo choo / airmass scaling / codeblock sync are structure-level
  edits; no car has run them.
- The **Defs** tab edits definition packs without sealing checksums and is
  read-only until you enable editing. Seal those images with the family's own
  tool.
- Generic DTC disable is value-located. Confirm on a bench; a wrong record can
  disable the wrong code or leave the ECU unhappy.

## Legal

- Removing the immobiliser, disabling emissions systems (EGR, DPF, SCR), deleting
  fault codes and modifying a vehicle's power are regulated in most countries.
  Off-road / competition use only where required.
- Emissions tampering may be a criminal offence (e.g. EU, US, UK). Check your
  local law before flashing.
- This software is provided without warranty of any kind. The authors are not
  liable for damage to vehicles, ECUs, property, or for regulatory consequences.

## Privacy

Files are processed in your browser; nothing is uploaded. The CLI runs locally.
