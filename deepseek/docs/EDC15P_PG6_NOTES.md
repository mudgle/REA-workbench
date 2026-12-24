# EDC15+ Funktionsbeschreibung (PG6, Bosch, 2002) - notes for our work

Source: `D:\EDC15+ Funktionsbeschreibung_PG6.pdf`, 779 pages, text extracted to
`C:\REA\edc15pg6.txt`. It is the Bosch functional description, not a map list:
no RAM addresses or flash offsets, but it names every function, signal and
calibration parameter. That is enough to understand what the ECU is doing and
to know what to look for in the disassembly.

## Idle governor (Leerlaufregler, LLR) - pages 48-63

- It is a **PI controller with a feed-forward (D) term**, run
  speed-synchronously (`2.4 Leerlaufregler`).
- There are **state parameter sets**: motor kalt, Anfahren, 1st-5th gear,
  Bremsen, LLR inactive. Each has its own P/I/D values and enable bits:
  `mrwLLP*`, `mrwLLI*`, `mrwLLD*` (e.g. `mrwLLPAF_`, `mrwLLIAF_`, `mrwLLDAF_`
  for the "Anfahren" state, page 63).
- The idle **setpoint** `mrmN_LLBAS` is switched by operating state, then
  **ramped** toward the new value with steps `mrwLLR_ANH` (up) and
  `mrwLLR_ABS` (down), page 55. A safety case jumps instead of ramping.
- The LLR is enabled/disabled by rpm thresholds `mrwLLR_EIN` / `mrwLLR_AUS`
  and the state machine is reported in `mrmCASE_L` (page 52-53). "Anfahren"
  requires: accelerator > 0, rpm above the idle setpoint, engine warm.
- The integrated idle setpoint maps are the usual `mrwWTAD_KF`,
  `mrwLLKLM`, `khmN_LLKWH`, `mrmN_LLCAN`, `mrwLLR_PWD`, etc.

**Consequence for the single-codeblock lope:** a static map cannot oscillate -
the setpoint is ramped and then held. To make one calibration hunt you must
either move the PI parameters (`mrwLLP*/mrwLLI*`) or the ramp steps
(`mrwLLR_ANH/ABS`) outside their stable range, or force the setpoint to chase
something. Those are calibration scalars; if we locate them we can shape one
codeblock into an unstable idle without any code patch.

## Rev limiting and fuel cut - pages 41, 130-133, 2.7

- `mrwHGB*` and the HGB state machine cut/limit injection quantity for
  speed/rev limiting; the request is withdrawn through a status bit, and the
  quantity change is slew-limited (`mrwHGB_ABS` / `mrwHGB_ANH`).
- Overrun fuel cut (`Schubabschaltung`, pages 84-85, 549+) has its own enable
  conditions and re-engagement ramps.
- These are exactly the mechanisms a launch/NLS/antilag patch has to
  influence: cut or hold IQ at a given rpm, keep it cut on overrun, and
  restore it on clutch release.

## Signals the launch/NLS/antilag patches need - pages 51-52, 8.16

The description gives the exact function/signal names:

- clutch / neutral: `dimKUP`
- brake: `dimBRE`
- vehicle speed: `fgmFGAKT` (from the FGG section, page 395+)
- engine speed: `dzmNmit`
- accelerator raw: `mrmPWG_roh`
- gear detection: `mrwGANG_*`, `mrwGANGCAN`
- idle state: `mrmCASE_L`
- rev/speed limiting: `mrwHGB*`

That matches what the new VAGSuite needs for launch/flat-shift/antilag. Once
those RAM cells are located for a given SW, the patch logic becomes the same
kind of stub we already write for the multimap.

## What this changes

1. The single-codeblock ghost cam can be attempted as a **calibration-only
   governor edit** (PI gains or setpoint ramp steps), not as a code patch -
   with the caveat that the result must be dialled in on a car.
2. The launch/NLS/antilag description in the new VAGSuite maps cleanly to the
   Bosch signals above; the missing piece remains the per-SW RAM addresses.
3. It gives us the names to look for while reversing the idle governor: a
   cluster of small P/I/D calibration values per state near the idle maps.

## Where it does not help

No addresses, no offsets, no map dimensions; it cannot by itself tell us
where `mrmN_LLBAS`, `dimKUP` or `fgmFGAKT` live in a given binary.
