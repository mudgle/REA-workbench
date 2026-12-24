# Bench test pack

All images are 512 KB EDC15P, checksum-verified, for bench use only.

| file | base | trigger | expected |
|---|---|---|---|
| `KC_multimap_gauge.bin` | 038906019KC stock | clutch + CANCEL | maps 1-2-3 step with clutch+SET; CANCEL cycles tacho rpm / IAT / boost; map persists over key-off |
| `KC_multimap_set.bin` | 038906019KC stock | clutch + SET | maps step 1-2-3; tacho flashes 1000/2000/3000 rpm; no IAT/boost |
| `AN_brake_tps.bin` | 038906019AN stock | brake + full throttle | maps step 1-2-3; tacho 1000/2000/3000; 5 s startup guard; EEPROM save |
| `KC_probe.bin` | 038906019KC stock | none | tacho parks per switch byte: rpm 100..6400 -> 0xC340..0xC37F |

## Procedures

### 1. Map switching (KC gauge / set)
1. Flash, key on, let idle settle (5 s guard).
2. Press clutch, then the stalk button (SET) and release - tacho should flash the new map number.
3. Repeat: 1 -> 2 -> 3 -> 1.
4. Key off, key on: the last map should still be active (EEPROM byte 0x20).
5. Gauge build: press CANCEL to cycle rpm -> IAT -> boost on the tacho.

### 2. Brake + throttle (AN)
1. With the engine running and the car stationary, press the brake pedal and hold full throttle.
2. Tacho should flash 1000/2000/3000 rpm for the map.
3. Release; repeat to step maps.
4. No switch should happen at key-on (5 s guard). If the car does switch at key-on, note it - the brake/throttle globals are read as pressed during init on that SW.

### 3. Trigger probe
1. Flash `KC_probe.bin`, key on (engine can be off).
2. Press the clutch pedal and read the tacho: rpm/100 - 1 + 0xC340 = RAM byte.
3. Press the stalk SET button and read the tacho.
4. Note both addresses, then flash the normal file back.
5. In the suite: Multimap -> "rpm seen" fields -> "-> bit 1/2" -> "Save for this SW".

### 4. Multimap + ghost (duo)
Not included as a file because the idle shaping is done on install:
1. Open the stock KC image in the suite, Multimap tab.
2. Tools -> Ghost cam -> "Add ghost to multimap" (shapes idle in 0x34/0x3C and installs duo).
3. Export and flash. At idle the selected bank alternates with 0x34 every ~640 ms.

## Result sheet

| test | result | notes |
|---|---|---|
| clutch+SET map step | | |
| EEPROM persistence | | |
| CANCEL gauge cycle | | |
| brake+full throttle | | |
| key-on false trigger | | |
| probe: clutch rpm | | |
| probe: SET rpm | | |
| duo lope at idle | | |
