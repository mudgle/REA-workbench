# Map check — 038906019DF / 1037360018

> This report covers the original three-map image. For the later Stage 2 /
> Stage 3 / Smoky build with EGR off, see `STAGE_MAPS.md`.

Checked on the final multimap image and the source tune. The multimap install
does **not** change any map data; the three calibration banks in the final image
are byte-identical to the supplied source.

## Map banks

| Map | DPP | File offset | Tacho flash | Notes |
|---|---|---|---|---|
| 1 | `0x34` | `0x50000` | 1000 rpm | 157 detected map objects |
| 2 | `0x38` | `0x60000` | 2000 rpm | 157 detected map objects |
| 3 | `0x3C` | `0x70000` | 3000 rpm | 157 detected; **boot bank** (stock starts here) |

Each bank has 157 detected map objects (103 named in maps 1/2; 102 named in map 3
after the axis changes described below). The three banks are distinct, non-empty,
and are the three banks switched by the multimap stub.

## What actually differs between the three maps

Most per-bank maps are identical. Pairing maps by relative offset, only these
objects differ:

| Map | Relative offset | Map 1 (`0x34`) | Map 2 (`0x38`) | Map 3 (`0x3C`) |
|---|---:|---|---|---|
| Injector duration 00 | `0x4492` | 4.20–37.88° | 4.05–36.80° | 4.05–36.80° |
| Injector duration 05 | `0x4FA2` | -5.25–15.84° | -5.09–15.40° | -5.09–15.40° |
| Boost target map | `0x6CBE` | 203–2000 mbar | 198–1950 mbar | 249–2450 mbar |
| Idle RPM (2) | `0x757C` | 904–1100 rpm | 904–1100 rpm | 832–1100 rpm |
| Water-temp LLR integrator | `0x75AA` | 14–38 | 14–38 | 10.16–38 |

Small raw-value differences also exist inside `Injector duration 05` between maps
2 and 3, even though the displayed extremes coincide. Map 3 also has different
axis data for **Injector duration 05**, **EGR 01** and **Idle RPM (2)**. At
relative offset `0x83A0`, maps 1/2 contain the detected EGR temperature map (6×5),
while map 3 has a different 7×5 **Engine Oil soot level map** detection. This is
a real map/axis layout difference in map 3, not a lost bank.

Map 1 is the highest-fuel variant (injector duration 00/05); map 2 is the mildest
boost/fuel variant; map 3 is the high-boost variant with lower idle/LLR values.
The exact map function names and units are those returned by the suite's map
detector for this software version.

## Shared maps

The 65 maps in the common `0x4C000–0x4FFFF` area are **shared by all three
banks** and are not switched by the multimap. This includes common functions such
as driver-wish and smoke-limiter maps. If those shared maps were edited, the edit
applies to all three map selections; it is not a per-map difference.

## Tool safety warnings seen on this tune

- **Boost target map 3 peaks at 2450 mbar.** The suite's generic ATD/VNT15
  envelope is 2350 mbar, so it emits a boost-fit warning. Map 3 is the boot bank.
  If this 4x4 has the stock turbo, review that target; if it has a larger/tuned
  turbo, the stock-envelope warning is less relevant.
- **Smoke limiter vs driver wish** (shared maps): peak smoke limiter 64.7 mg vs
  driver wish 66.0 mg in the suite's check, so the tool reports fuel clipping.
  This is a calibration judgement, not a multimap-install error.

## Bottom line

The three different tunes are present and distinct, but they differ in only a
small set of per-bank maps plus some axis and one layout region; most maps are
common. No map data was overwritten by the multimap installation. Bench-test
map 1 / 2 / 3 selection and verify that the variant you expect is the one you
want for the 4x4 before road use.
