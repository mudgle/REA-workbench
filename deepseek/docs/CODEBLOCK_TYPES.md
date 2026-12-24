# EDC15P codeblock IDs: 1 = automatic, 2 = manual, 3 = 4x4

The codeblock browser exposes a numeric **Code ID** for every 64 KB codeblock.
Across the DF, KC and CK files tested, that ID is the map/gearbox variant:

| Codeblock ID | Variant | Typical map label |
|---:|---|---|
| **1** | automatic | `[codeblock 1]` / automatic source |
| **2** | manual | `[codeblock 2, manual]` |
| **3** | 4x4 | `[codeblock 3, 4x4]` |

This is an ID-value mapping. **Do not infer the ID from the file position alone.**
The same ID can move between DPP slots on different software versions.

## Where the ID byte is

The codeblock's address-ID field points at the codeblock ID byte. The byte is the
first byte of the small codeblock metadata record at that address. It is the
variant discriminator verified in this work; the following bytes are metadata,
so do not overwrite them casually. Preserve the ID byte on a copy, and preserve
the whole record once its fields are verified for that software version.

Known layouts:

| Software | Address-ID values (block 2 / 3 / 1 positions) | ID offset from full 64 KB block | ID offset from `mm_core` bank start |
|---|---|---|---|
| DF `1037360018` | `0x51B62` / `0x61B62` / `0x71B62` | `+0x5B62` | `+0x1B62` |
| CK `1037360763` | `0x51B62` / `0x61B62` / `0x71B62` | `+0x5B62` | `+0x1B62` |
| KC `1037366500` | `0x51CB8` / `0x61CB8` / `0x71CB8` | `+0x5CB8` | `+0x1CB8` |

The absolute values above are the address-ID values reported for the tested
files. A software version not in this table needs its own address or a parser
read; do not guess a block offset for it.

## What the files show

The mapping was confirmed with the application's own parser and browser:

- **DF `1037360018`** — block at `0x4C000` = ID `02` manual;
  block at `0x5C000` = ID `03` 4x4; block at `0x6C000` = ID `01` automatic.
- **KC `1037366500`** — original has ID `02` manual at `0x4C000` and ID `01`
  automatic at `0x6C000`; the empty slot at `0x5C000` becomes ID `03` 4x4 after
  the 4x4 donor is copied in.
- **CK `1037360763`** — block at `0x4C000` = ID `03` 4x4; block at `0x6C000`
  = ID `02` manual; the ID `01` slot is erased. This is why CK's slot order is
  not the same as DF's even though the ID-to-variant mapping is identical.

The browser's **Gearbox Type** column and the ID are separate observations. The
browser can show `Manual` for all three blocks when all three map sets are copied
from a manual-gearbox source. The ID bytes still identify the map records. The
map-list suffix `4x4` is a map/drivetrain variant, not the browser gearbox field.

## Tool implementation

`mm_core.js` now exposes:

- `MM.CB_TYPES` — `{1: "automatic", 2: "manual", 3: "4x4"}`
- `MM.codeblockIds(buf)` — reads the ID at each block's known address-ID and
  returns the ID/type per DPP slot
- `MM.codeblockType(id)` — maps one ID to its variant
- `bankInfo` labels — `CB1 automatic`, `CB2 manual`, `CB3 4x4`

The web UI uses the file-derived ID/type labels. **Copying a codeblock preserves
the target block's ID byte** when the target is populated, so a map copy does not
silently turn every bank into `CB3`. An empty target receives the missing
codeblock ID (for example, filling KC's empty slot assigns ID `03`, while CK
360763's empty slot would receive ID `01`).

The multimap stub's **RL1 selector** is a different numbering:
`RL1=1` selects DPP `0x34`, `RL1=2` selects DPP `0x38`, and `RL1=3` selects the
boot bank DPP `0x3C`. Do not label the RL1 selector value as the codeblock ID.

## Practical rule for copies and builds

When making a multimap or a manual-4x4 build:

1. Copy the map/calibration payload.
2. Preserve the target codeblock's ID byte if the target was already populated.
3. Verify the resulting file in the codeblock browser: the three blocks should
   show the intended IDs/types (or the intended deliberate duplication).
4. Re-seal checksums after writing the ID byte.

The DF manual-4x4 build initially lost these IDs because it cloned the whole
64 KB block. Restoring `02/03/01` at block-relative `0x5B62` fixed the
Injector-duration listing and produced three distinct codeblock entries.
