# Finding the RAM variables (clutch, brake, speed, rpm, pedal) in an EDC15P

The launch/NLS/antilag patches need the per-SW RAM cells the ECU itself uses:

```
dimKUP      clutch / neutral        (bit)
dimBRE      brake                   (bit)
fgmFGAKT    vehicle speed           (word)
dzmNmit     engine speed            (word)
mrmPWG_roh  accelerator raw         (word)
```

These are RAM, not calibration, so an OLS/DAMOS map list does not contain them.
They can be found statically with free tools; no IDA licence or debugger is
required.

## Tools

- **Ghidra** (free) - the only essential tool. C166 module: `C166:LE:16:default`.
- **Python** - batch pattern scans across the corpus (we already use it).
- **Our suite** - calibration addresses, map shapes, checksum/reseal.
- Optional: ExternalMapEditor/OLS for calibration names, a bench ECU or C166 emulator for
  confirmation. IDA Pro is not needed.

## Method A - anchor on a known calibration parameter

We know the calibration addresses from the OLS, e.g. for 370445:

```
0xD21CC  idle setpoint (stationary warm, 880 rpm)
0xD21DC  mrwLLR_UBR   speed threshold, braking
0xD21DE  mrwLLR_EIN   lower rpm limit for idle control
0xD21E0  mrwLLR_AUS   upper rpm limit for idle control
0xD21D4  mrwLLR_ANH   idle ramp up
```

The LLR state machine must compare the live signals against these values.
Find the code that references the parameter, then read the other operand:

1. Ghidra: import the binary raw, base `0x80000`, language
   `C166:LE:16:default`, run auto-analysis (a 512 KB image takes seconds).
2. Search > For Scalars for the parameter address (e.g. `0xD21E0`) and for its
   low word `0x21E0` (C166 code often uses DPP + 16-bit offset).
3. Open each hit, follow the function to the `cmp`/`sub` against that value.
4. The **other operand is the RAM variable**:
   - compare against `mrwLLR_EIN/AUS` -> that operand is `dzmNmit` (rpm)
   - compare against `mrwLLR_UBR` -> `fgmFGAKT` (vehicle speed)
   - compare against a pedal threshold -> `mrmPWG_roh`
5. Rename it in Ghidra (L), set the type (byte/word), then verify by finding
   **writes** to it (Search > For Writes / cross-references): the writer is the
   sensor path - a port pin for clutch/brake, the crank-timer path for rpm,
   the speed-pulse path for speed.

## Method B - follow the pointer-slot initialisation

C166 code cannot address 512 KB directly; it reaches maps and curves through
RAM pointer slots that are filled at startup. In 370445 there is an init block
at `0x1CF42` that stores flash pointers into RAM:

```
0x1CF7A: mov r4,0xC27E ; mov 0xC41C,r4
0x1CF82: mov r5,0xC06E ; mov 0xC41E,r5
0x1CF92: mov r3,0xC08E ; mov 0xC420,r3
0x1CF9A: mov r1,0xC0B0 ; mov 0xC422,r1
```

So `0xC41C..0xC424` is a RAM pointer table. The functions that read those
slots are the map/curve consumers - one of them is the LLR. Find xrefs to the
slot addresses, and the surrounding code gives you both the calibration block
and the live RAM variables it compares against.

## Method C - start from the sensor, not the map

For the two switch inputs it is often faster to go forward:

1. Find the port-pin read (e.g. a `jb`/`jbc` on a Px.y bit) in the input
   processing functions.
2. Follow the value until it is stored into a RAM byte; that byte is
   `dimKUP`/`dimBRE`.
3. Cross-check: the PG6 description says clutch/neutral and brake are tested
   together with pedal and speed in the LLR state selection, so the same RAM
   byte must appear near those comparisons.

## Method D - confirm dynamically (optional)

Static naming is a hypothesis until confirmed. Cheap confirmations:

- Ghidra's C166 emulator: set a breakpoint on the RAM cell, feed a value,
  watch the branch.
- Bench ECU: read the cell over CCP/KWP while pressing the clutch (the new
  RefSuite already speaks to the ECU; a simple logger is enough).
- A road log where the cell moves only when the clutch is pressed.

## Transferring to other SWs

RAM addresses change per SW, so you cannot copy the numbers. Instead:

1. Build a byte signature of the accessor function around the anchor reference
   (wildcard the calibration address and RAM operands).
2. Scan every binary, keep the matches, and **read the RAM operand out of the
   matched code** - that is the new SW's variable.
3. Validate: the candidate must be written by the expected sensor path and be
   compared against the same calibration anchor.

This is exactly the signature method that already located the launch map in
214/235 files and the LLR block in the OLS software.

## Confirmed starting points (community + our tables)

The EDC15 community work on the CAN buffer gives a reliable entry point:

- `dimKUP` (clutch) is a **digital input bit**: `dioROH1.7` in the Bosch
  description, and a global RAM byte in practice. On the 038906019 family it is
  **`0xC370`**, bit 0 (`B_kuppl`). This matches the clutch bits already in our
  multimap `TRIGGER_TABLE`.
- The CAN transmit buffer is easy to find: search for the message ids
  (`0x280`, `0x288`, `0x380`, ...) and the code that stores them. Clutch is
  bit 4 of byte 0 of the `0x280` frame; brake is in the `0x288` frame.
- The global is reached from the frame writer: the frame bit is copied from a
  temporary (`word_C49A+1` in the community example), and that temporary is
  loaded from the global (`byte_C370`). Follow the xref back one level.

Practical recipe for a new SW:

1. Find the `0x280`/`0x288` CAN init (immediate ids stored to consecutive RAM).
2. Find the writer that sets the clutch bit in the `0x280` frame.
3. Look at what it copies from - that is the temporary.
4. Search xrefs to the temporary; the source of the copy is the global
   clutch byte (`dimKUP`).
5. The brake byte is found the same way in the `0x288` writer.

Vehicle speed (`fgmFGAKT`) is a 16-bit value; the fastest anchor is the map
`mrwCWTFKOR` (water-temperature weighting = f(temp, speed)) whose second axis
is speed. Find the code reading that map and the word it feeds.

Engine speed (`dzmNmit`) is the value in `r4` at the tachometer/CAN writer
(`0x94780` region in the community example) before the `*4` scaling.
