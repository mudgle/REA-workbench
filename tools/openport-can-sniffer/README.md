# OpenPort 2.0 CAN switch finder

A small, read-only J2534 CAN sniffer for finding which CAN frame and bit changes
when a button, stalk, clutch, brake or accelerator pedal is operated. It is
intended as a discovery aid for EDC15P/ME7.5 multimap input research.

It uses a **raw CAN** J2534 channel on OBD-II pins 6/14 and passes every 11-bit
CAN ID. It never calls `PassThruWriteMsgs` and does not read or change ECU memory.

> **What it finds:** CAN IDs, payload bytes and bits, for example
> `CAN 0x388 byte 1 bit 4 0 -> 1`.
>
> **What it does not find:** internal ECU RAM addresses such as the EDC15P
> multimapper's `0xC36E` / `0xC374` trigger bytes. Those are CPU memory, not CAN
> IDs. Once a CAN bit is identified, you still need to map it to the ECU's CAN
> receive buffer or to a RAM mirror in the firmware. The tachometer probe
> (`C340`–`C37F`) is the complementary tool for finding the RAM address directly.

## Requirements

- Windows and a Tactrix OpenPort 2.0 (or another J2534 PassThru interface).
- Python 3.8 or newer. No third-party Python packages are required.
- A J2534 driver for the interface. The official OpenPort 2.0 J2534 DLL is
  generally **32-bit**, so run the script with 32-bit Python (for example
  `py -3-32`) when using that DLL. A 64-bit J2534 DLL can be used instead; pass
  its path with `--dll`.

Check the registered providers first:

```powershell
py -3-32 openport_can_switch_sniffer.py --list-providers
```

If OpenPort is not listed, install its J2534 driver or pass its DLL explicitly:

```powershell
py -3-32 openport_can_switch_sniffer.py --dll "C:\...\op20pt32.dll"
```

## Run

Connect the OpenPort to the car's OBD-II socket, switch the ignition on, then:

```powershell
py -3-32 openport_can_switch_sniffer.py
```

The default raw-CAN speed is **500000 bit/s**. If no frames arrive, check the
ignition and vehicle CAN wiring, then try `--baud 250000`, `--baud 125000` or
`--baud 100000`.

For each test:

1. Type a label such as `clutch`, `brake`, `throttle`, `SET`, `CANCEL` or `AC`.
2. Leave the controls alone during the quiet baseline window.
3. At `GO`, press and **hold** the control for the capture window, then release.
4. Repeat a few times and compare the same changed bits across runs.

Only bits that were **stable during the baseline** are reported. This suppresses
rolling counters and other bits that are already toggling while idle. Both
held/latching changes and momentary pulses are reported; the JSON includes a
`changed_at_end` flag.

Useful options:

```powershell
# longer windows
py -3-32 openport_can_switch_sniffer.py --baseline 2 --capture 5

# one labelled capture, no interactive prompt
py -3-32 openport_can_switch_sniffer.py --label clutch

# include 29-bit IDs too
py -3-32 openport_can_switch_sniffer.py --both-ids
```

Reports are written to `.\can_switch_reports\YYYYMMDD_HHMMSS_<label>.json`.

## Reading the output

Example:

```text
CAN 0x388  len 6  00 00 00 00 00 00 -> 00 00 00 00 00 00
    byte 1 bit 4  0 -> 1  [held at end]
    byte 2 bit 0  0 -> 1  [pulse/transient]
```

- `CAN 0x388` is the 11-bit CAN identifier.
- `byte 0` is the first CAN payload byte. The 4-byte CAN ID header is stripped.
- `bit 0` is the least-significant bit of the payload byte.
- `[held at end]` means the bit was still different from baseline at the end of
  the capture window (a held pedal or a toggled/latching button).
- `[pulse/transient]` means it changed at least once during the capture and had
  returned to baseline by the end (a momentary switch).

Expect more candidates than just the switch: engine/ABS/cluster messages may
change for other reasons. Repeat tests and look for the same bit changing
consistently and only when the intended control is operated.

## Limits

- It sees the CAN bus(s) exposed on OBD-II pins 6/14 through the car's gateway or
  diagnostic wiring. A signal sent only on a private bus, a K-line, a LIN wire, or
  a directly wired switch will not appear here. A no-frame result does not by
  itself prove that no switch exists.
- Standard 11-bit CAN is the default. Use `--both-ids` for vehicles that have
  29-bit IDs as well.
- J2534 raw CAN is receive-only here, but the interface still behaves as a CAN
  node (it may acknowledge valid frames). No diagnostic requests are sent.
- No RAM or flash is read. This is not a substitute for the in-ECU tachometer
  probe when the goal is an internal RAM trigger address.
- The synthetic analysis logic can be tested without a cable:

```powershell
py -3-32 openport_can_switch_sniffer.py --selftest
```

## Troubleshooting

- **`No OpenPort J2534 provider is registered`** — install/register the J2534
  driver, run from a 32-bit interpreter when using the official DLL, or use
  `--dll`.
- **`LoadLibrary` fails with an architecture error** — Python and the J2534 DLL
  differ in bitness. Use 32-bit Python for the official 32-bit OpenPort DLL, or a
  64-bit J2534 DLL with 64-bit Python.
- **No CAN frames** — ignition on; try other baud rates; confirm the vehicle has
  CAN on pins 6/14; confirm no other program holds the interface. If the vehicle
  only exposes K-line at the diagnostic socket, this script cannot see it.
- **Many candidate bits** — use a longer baseline, run with engine off for static
  switches, repeat each control, and compare reports.
