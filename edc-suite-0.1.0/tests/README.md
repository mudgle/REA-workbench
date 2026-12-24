# Tests

These suites validate the engines against real EDC15P images. They expect a
private corpus in `../originals/`:

- `test_019DF_1037360018.bin`
- `test_019CC_1037354372.bin`
- `test_019CJ_1037354461.bin`
- `donor_immo_off.bin`, `passat_ori.bin`, `passatEK_ori.bin`

No images are shipped with this release (they contain customer data).

- `suite_test.js` - suite engine, Stage 1/2/3, tools, DTC, Defs, checksums
- `cli_test.js`   - the Node CLI end to end
- `web_test.js`   - web multimap app against the Python reference
- `selftest.py`   - Python CLI + checksum engine byte-exactness
