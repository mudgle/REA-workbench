# EDC15P Multimap Studio — web app

Open **`index.html`** — one self-contained file, no server, no install.
Everything (parsing, patching, checksum re-seal, download) happens in the browser
tab; the file never leaves the machine.

## What it does

1. **Load** a 512 KB EDC15P image (drag & drop or pick a file).
2. **Parse**: part number, software number, multimap hook, EEPROM write routine,
   the three codeblock banks and the checksum layout, plus a "stale block will be
   repaired" notice when needed.
3. **Install the multimap** in either flavour — both save the active map to
   **EEPROM byte 0x20** (survives key-off) and both are VIN-free:
   * **With gauge toggle** — clutch + cruise **CANCEL** cycles the tacho between
     rpm, intake-air temperature and boost; clutch + cruise **SET** steps maps.
   * **Without gauge toggle** — tacho always shows rpm; SET still steps maps.
4. **Copy codeblocks (DPP banks)** — pick the source DPP (0x34 / 0x38 / 0x3C) and
   the target slots. Empty slots are filled freely; populated slots require the
   explicit overwrite checkbox. The ECU boots on **0x3C** on every image tested;
   which gearbox/equipment variant lives in 0x34/0x38 is decided by the car's
   coding, not by the file — **check the coding with a diagnostic tool first**.
5. **Remove the VIN lock** from an already installed, VIN-locked stub (e.g. the
   donor image) — 4-byte gate plus the dead compare block.
6. **Download** the modified `.bin` (checksums re-sealed in the file's own layout)
   or **reset** to the loaded original at any time.

The panel stays honest: it shows the exact hook/CALLS/stub addresses, the bytes
changed, and the checksum status after every operation.

## Files

| file | role |
|---|---|
| `index.html` | the built, self-contained app — this is the one to open |
| `app.html` | UI source (loads `mm_core.js`) |
| `mm_core.js` | engine: checksum, stub, hook/EE search, install/clone/strip (also used by Node tests) |
| `build.py` | inlines `mm_core.js` into `app.html` → `index.html` |
| `_browser_test.html` | headless test: browser engine output must equal the Python tool byte-for-byte |
| `_ui_test.html` | headless test: loads `index.html` in an iframe, feeds a file, clicks Install |

Rebuild after editing `app.html` or `mm_core.js`:

```bat
python web\build.py
```

## Tests

The engine is tested twice:

```bat
node tests\web_test.js        :: browser engine vs Python tool, byte-for-byte
python tests\selftest.py      :: Python CLI regression
```

The two headless browser pages need a local HTTP server (they `fetch()` the sample
images, which `file://` blocks):

```bat
python -m http.server 8765 --bind 127.0.0.1 --directory deepseek
:: then, in another shell:
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8765/web/_ui_test.html
chrome --headless=new --disable-gpu --dump-dom http://127.0.0.1:8765/web/_browser_test.html
```

Both print `RESULT: PASS` when the browser produces byte-identical output to the
Python tool for: install with gauge, install without gauge, clone+install, and
VIN-lock removal.
