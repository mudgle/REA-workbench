"""Verify the bench-confirmed VWK503MH 00AE auto-trigger FullSweep block.

The final block is the 380-byte hayperek FullSweep block with:
  - the two stuck state gates initialised in code (see below)
  - the verified no-immo-LED serializer record 0148D8 <- 00 added
  - its header/trailer updated

The block was bench-tested on the user's VWK503MH 00AE cluster on 2026-12-24:
normal power-cycle -> full sweep runs, immobilizer LED off after the sweep.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import vwcluster_tool as t

FINAL_HEX = Path(__file__).with_name("fullsweep503mh_00AE_autotrigger_noimmo.hex")
STOCK_HEX = Path(__file__).with_name("fullsweep503mh_00AE.hex")

b = bytes.fromhex(FINAL_HEX.read_text())
stock = bytes.fromhex(STOCK_HEX.read_text())

assert len(b) == 384, len(b)
assert len(stock) == 380, len(stock)

p = t.parse_patch_bytes(b, "VWK503")
assert p["valid"], p["reasons"]
assert p["header"].hex() == "101a600100ae"
assert p["code_len"] == 352 and p["data_len"] == 26
assert p["trailer"].hex() == "007f"
assert p["trailer_exact"]
assert p["rom_id"] == "00AE"

records = p["patches"]
assert len(records) == 6, records
assert records[-1] == (0x0148D8, 0x00), records[-1]
assert records[:-1] == [
    (0x0055F9, 0x4C), (0x0055FA, 0x83), (0x0055FB, 0x0E),
    (0x014659, 0x26), (0x01465A, 0x0F),
]

# The sweep code is unchanged from the stock 380-byte block except the two
# gate-initialisation edits (all addresses are block offsets).
code_final = b[6:6 + 352]
code_stock = stock[6:6 + 352]
assert len(code_final) == len(code_stock) == 352

# Initial $0F24 state byte: block offset 6 + (0x0F24 - 0x0E83) = 0xA7.
assert code_stock[0x0F24 - 0x0E83] == 0x01
assert code_final[0x0F24 - 0x0E83] == 0x00

# 0x0EA6..0x0EA9: CPY #$03 / BCS -> TAY / STZ $0CC1
off = 0x0EA6 - 0x0E83
assert code_stock[off:off + 4] == bytes.fromhex("c0 03 b0 e6")
assert code_final[off:off + 4] == bytes.fromhex("a8 9c c1 0c")

# Only the H0 byte and those code bytes differ between the stock and final
# declared code blocks. (The payload is 4 bytes longer in the final block.)
diffs = [(i, code_stock[i], code_final[i]) for i in range(352)
         if code_stock[i] != code_final[i]]
assert [d[0] for d in diffs] == list(range(off, off + 4)) + [0x0F24 - 0x0E83], diffs

# Final data block = stock records + 0148D8 record + new trailer.
stock_data = stock[6 + 352:6 + 352 + 22]
assert b[6 + 352:6 + 352 + 26] == stock_data[:20] + bytes.fromhex("01 48 D8 00 00 7F")

print("PASS: final 384-byte block valid")
print("  header:", p["header"].hex(" "))
print("  code/data:", p["code_len"], "/", p["data_len"], "records:", len(records))
print("  F24 init 01->00; 0EA6..0EA9 CPY#3/BCS -> TAY/STZ $0CC1")
print("  record 0148D8 <- 00 present; trailer 00 7F exact")
print("  expected hashes:")
import hashlib
print("  block:", hashlib.sha256(b).hexdigest().upper())
