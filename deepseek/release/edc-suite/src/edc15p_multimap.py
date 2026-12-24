#!/usr/bin/env python3
"""
EDC15P universal multimap tool
==============================

Installs a VIN-free, 3-map seat switch (clutch + cruise buttons) into Bosch
EDC15P (Infineon C167) 512 KB flash images, relocating the tested donor stub
by AOB signature so the same patch can be applied to several software versions.

Also clones a DPP "codeblock" (the 48 KB calibration bank the multimap selects
through DPP0/DPP1/DPP2 = 0x34/0x38/0x3C) over the other slots, so a car never
lands on a mismatched gearbox/equipment dataset.

Commands
--------
  info     <file>                     show SW id, hook, EE_WRITE, codeblocks, free space
  install  <in> <out> [options]       install the multimap (+ optional codeblock clone)
  clone    <in> <out> --from SRC      copy one codeblock over the others
  verify   <file>                     checksums + patch structure

Examples
--------
  python edc15p_multimap.py info  test_019DF_1037360018.bin
  python edc15p_multimap.py install test_019DF_1037360018.bin out.bin
  python edc15p_multimap.py install in.bin out.bin --clone stock --ensure 3
  python edc15p_multimap.py clone in.bin out.bin --from stock --to all --overwrite

The installer only ever writes: the stub in erased (0xC3) flash, a 4-byte
CALLS at the hook site, an optional codeblock copy, and the checksum words.
Everything else is left byte-identical.
"""

import argparse
import json
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edc15p_checksum as ck

# ----------------------------------------------------------------------------
# EDC15P memory map (file offsets; file 0 == CPU 0x80000)
# ----------------------------------------------------------------------------
FLASH_BASE = 0x80000
IMAGE_SIZE = 0x80000
BANK_LEN = 0xC000                      # 48 KB per codeblock = DPP0+DPP1+DPP2 pages
# slot -> DPP page written to DPP0..DPP2 (SFR 0xFE00/02/04)
CODEBLOCKS = [
    # name   dpp   file offset   note
    ("cb1",  0x3C, 0x70000, "start codeblock: the ECU boots with DPP0=0x3C on every image tested"),
    ("cb2",  0x34, 0x50000, "alternate dataset"),
    ("cb3",  0x38, 0x60000, "alternate dataset"),
]
BY_DPP = {d: (n, o) for n, d, o, _ in CODEBLOCKS}

# ----------------------------------------------------------------------------
# The donor stub: byte-exact 676 B routine extracted from the bench-tested
# 038906019KC / 1037366500 multimap image at file offset 0x1A000.
# Behaviour (see docs/REVERSE_ENGINEERING.md):
#   * first call after flashing initialises its RAM flags
#   * pending map save -> EEPROM byte 0x20 via the ECU's own EE_WRITE
#   * applies the saved map (DPP0/1/2 = 34/35/36, 38/39/3A or 3C/3D/3E)
#   * clutch + cruise-SET edge  -> next map, flash map number on the tacho
#   * clutch + cruise-CANCEL edge -> tacho shows rpm / boost / IAT
#   * replays the two stock instructions displaced by the hook, then RETS
# The VIN gate is removed by this tool (see VIN_GATE_*).
# ----------------------------------------------------------------------------
STUB_HEX = (
    "E6F1FFFF42F124C83D05E001F6F124C8F6F126C8E00142F124C82D1CECF0ECF2ECF3ECF5ECF6E6F30080E6070800F2F1"
    "24C8F051E6F22000DA096A0306F200C8B9A2E001F6F124C8FCF6FCF5FCF3FCF2FCF0007FF3F226C88AF17D00F3F240C9"
    "57F2DA0047F28D003D75F3F241C957F2DA0047F28C003D6EF3F242C957F2DA0047F28D003D67F3F243C957F2DA0047F2"
    "80003D60F3F244C957F2DA0047F280003D59F3F245C957F2DA0047F280003D52F3F246C957F2DA0047F2E9003D4BF3F2"
    "47C957F2DA0047F298003D44F3F248C957F2DA0047F280003D3DF3F249C957F2DA0047F2EE003D36F3F24AC957F2DA00"
    "47F29F003D2FF3F24BC957F2DA0047F2E9003D28F3F24CC957F2DA0047F2EA003D21F3F24DC957F2DA0047F2ED003D1A"
    "F3F24EC957F2DA0047F2EE003D13F3F24FC957F2DA0047F2E9003D0CF3F250C957F2DA0047F2E3003D05E112F7F226C8"
    "0D1C0D5D0D2AF3F26EC39AF15800F3F274C39AF10400E112F7F220CB0D50F3F220CB2D4DE102F7F220CBF3F221CB3D24"
    "E7F2FF00F7F221CB0D42F3F220C849212D0549222D0B49232D100DDDE6003400E6013500E60236000DD60D79E6003800"
    "E6013900E6023A000DCEE6003C00E6013D00E6023E000DC7460034002D0D460038002D14E112F7F224C8E6003400E601"
    "3500E60236000D13E122F7F224C8E6003800E6013900E6023A000D09E132F7F224C8E6003C00E6013D00E6023E00F3F2"
    "21CB2D122921F7F221CB460034003D03E6F4A00F0D3C460038003D03E6F4401F0D36E6F4E02E0D33F3F26EC39AF12900"
    "F3F277C39AF10400E112F7F222CB0D21F3F222CB2D1EE102F7F222CBF3F223CB0921F7F223CB49232D100D13F2F436C0"
    "5C240D15C2F111CBE6F94B000B19F2F40EFE26F4C0125C240D0AE102F7F223CB0D06F3F223CB49212DE949222DEB0804"
    "F094DB00"
)
STUB = bytes.fromhex(STUB_HEX)
STUB_LEN = len(STUB)                                    # 676
assert STUB_LEN == 676 and len(STUB_HEX) // 2 == STUB_LEN

# Stub patch points (offsets inside the stub)
OFF_EE_CALLS = 0x38       # 4 bytes: DA seg lo hi -> target EE_WRITE routine
OFF_VIN_GATE = 0x54       # 4 bytes: F3 F2 26 C8 = "movb RL1,[0xC826]"
VIN_GATE_PATCH = bytes.fromhex("E7F20100")   # movb RL1,#1  -> JB r1.0 always taken
VIN_BLOCK = (0x5C, 0x156)  # dead once the gate is removed: VIN constants + compares
OFF_TACHO = {0x34: 0x220, 0x38: 0x22C, 0x3C: 0x232}   # E6 F4 lo hi (rpm shown per map)
OFF_NOPERSIST = 0x1A      # 2D 1C (jmpr cc_EQ) -> 0D 1C (jmpr cc_UC): never write EEPROM
OFF_GAUGE = 0x292         # F3 F2 (movb RL1,[0xCB23]) -> 0D 05 (jmpr cc_UC,0x29E):
                          # skips the IAT/boost display dispatch, tacho stays rpm
GAUGE_OFF_PATCH = bytes.fromhex("0D05")  # C166 JMPR displacement counts WORDS: 0x294+2*5 = 0x29E

# EEPROM byte the stub persists the active map in. This is the reserved free byte
# on every EDC15 ECU (same place on all software versions), so it needs no
# per-file probing; the stub writes this one byte through the stock EE_WRITE
# routine and mirrors it at RAM 0xC820.
EEPROM_SLOT = 0x20

# ----------------------------------------------------------------------------
# AOB signatures
# ----------------------------------------------------------------------------
# The hook: two stock instructions (08 04 F0 94 = add r0,#4 ; mov r9,r4) inside
# the cluster/tacho routine, followed by the code that consumes r9.
HOOK_SIG = "08 04 F0 94 F7 F8 ?? ?? F0 49 BC 84"
# The same site after installation: CALLS seg off + the untouched tail.
HOOK_SIG_PATCHED = "DA ?? ?? ?? F7 F8 ?? ?? F0 49 BC 84"

# The ECU's EEPROM byte-write routine, shape-identical across the tested SWs
# (only the absolute targets of its three CALLS differ -> wildcarded).
EE_SIG = (
    "DA ?? ?? ?? 8A F2 15 F0 C0 54 5C 94 76 F4 80 AC "
    "DA ?? ?? ?? 4D 0E E7 F8 80 00 F1 94 "
    "DA ?? ?? ?? 4D 08 E7 F8 80 00 F1 9A "
    "DA ?? ?? ?? 4D 02 DA ?? ?? ?? DB 00"
)

# Immobiliser switch: 12-byte record that occurs once per calibration bank,
# followed by 0x01 (immo on) / 0xFF (immo off) at +9.  Derived from the supplied
# "IMMO OFF FLASH" image, whose only difference to the working multimap donor is
# this byte in each bank (the donor's checksums were left stale; the tool re-seals).
IMMO_SIG = "70 17 70 17 30 75 08 00 2C"

# Boot checksum-verify switch: `cmpb RL4,#0xD1` + `jmpr cc_EQ, verify-ok`.
# Stock images have 0x2D at +4 (cc_EQ, verify runs), images flashed with the
# verify bypass have 0x0D (cc_NE, verification skipped). The KC multimap donor
# already carries 0x0D, which is why its block checksums are stale yet it runs.
CK_VERIFY_SIG = "47 F8 D1 00"
CK_VERIFY_ACTIVE = 0x2D
CK_VERIFY_DELETED = 0x0D
IMMO_ON = 0x01
IMMO_OFF = 0xFF

# Per-SW address table of the versions in the test set (all found by the
# signatures above; kept only for reporting / regression checks).
KNOWN_SW = {
    "1037366500": dict(hook=0x94784, ee_write=0x9036A, stub=0x9A000, family="Edc15pV41"),
    "1037360018": dict(hook=0x9461E, ee_write=0x902BE, family="Edc15pV41"),
    "1037360447": dict(hook=0x9461E, ee_write=0x902BE, family="Edc15pV41"),
    "1037354372": dict(hook=0xA8298, ee_write=0x90CFC, family="Edc15pV41V2"),
    "1037354461": dict(hook=0xA8298, ee_write=0x90CFC, family="Edc15pV41V2"),
}


# ----------------------------------------------------------------------------
# helpers
# ----------------------------------------------------------------------------
def parse_pattern(sig):
    toks = sig.split()
    return [(None if t in ("??", "?") else int(t, 16)) for t in toks]


def aob_find(buf, sig, start=0, end=None, limit=None):
    """Find all offsets of a wildcard byte pattern."""
    pat = parse_pattern(sig)
    n = len(pat)
    end = len(buf) - n if end is None else end
    out = []
    first = pat[0]
    i = start
    while i <= end:
        if first is not None:
            j = buf.find(bytes([first]), i, end + 1)
            if j < 0:
                break
            i = j
        ok = True
        for k in range(n):
            p = pat[k]
            if p is not None and buf[i + k] != p:
                ok = False
                break
        if ok:
            out.append(i)
            if limit and len(out) >= limit:
                break
            i += n
        else:
            i += 1
    return out


def sw_id(buf):
    """Return dict with the VAG part/SW numbers found in the image."""
    txt = bytes(buf).decode("latin-1")
    import re
    part = None
    m = re.search(r"(0\d{2}9060\d{2,3}[A-Z]{0,2})\s+\d,\dl", txt)
    if m:
        part = m.group(1)
    sw = None
    for m in re.finditer(r"1037\d{6}", txt):
        sw = m.group(0)
        break
    return dict(part=part, sw=sw)


def bank_info(buf):
    """Per-codeblock stats: C3/FF fill, population, sha1."""
    import hashlib
    out = []
    for name, dpp, off, note in CODEBLOCKS:
        b = bytes(buf[off:off + BANK_LEN])
        c3 = b.count(0xC3)
        ff = b.count(0xFF)
        out.append(dict(
            name=name, dpp=dpp, offset=off, cpu=off + FLASH_BASE,
            c3_pct=round(100.0 * c3 / BANK_LEN, 2),
            ff_pct=round(100.0 * ff / BANK_LEN, 2),
            empty=(c3 + ff) >= 0.98 * BANK_LEN,
            sha1=hashlib.sha1(b).hexdigest()[:12],
            note=note,
        ))
    return out


def find_hook(buf):
    """Locate the stock hook site. Returns (offset, patched_target or None)."""
    for off in aob_find(buf, HOOK_SIG, 0, 0x7C000):
        return off, None
    # already installed?
    for off in aob_find(buf, HOOK_SIG_PATCHED, 0, 0x7C000):
        if buf[off] == 0xDA:
            tgt = (buf[off + 1] << 16) | buf[off + 2] | (buf[off + 3] << 8)
            return off, tgt
    return None, None


def find_ee_write(buf):
    hits = aob_find(buf, EE_SIG, 0, 0x7C000)
    return hits[0] if hits else None


def is_erased(buf, off, size):
    return all(x == 0xC3 for x in buf[off:off + size])


def bank_empty(buf, off):
    """A codeblock slot counts as free when it is >=98% erased (0xC3/0xFF).

    A trailing 4-byte checksum word may sit in the slot; it is ignored by the
    fill ratio."""
    b = bytes(buf[off:off + BANK_LEN])
    return (b.count(0xC3) + b.count(0xFF)) >= 0.98 * BANK_LEN


def find_free(buf, size, avoid=()):
    """Find a run of >=size erased (0xC3) bytes, preferably in the code area."""
    runs = []
    i = 0x10000
    end = 0x7C000
    while i < end:
        if buf[i] == 0xC3:
            j = i
            while j < end and buf[j] == 0xC3:
                j += 1
            if j - i >= size:
                runs.append((i, j))
            i = j
        else:
            i += 1

    def overlaps_bank(a, b):
        return not (b <= 0x50000 or a >= 0x7C000)

    def overlaps_avoid(a, b):
        return any(not (b <= x or a >= y) for x, y in avoid)

    # preference: below the calibration banks, aligned, largest
    cand = [r for r in runs if r[1] <= 0x4C000 and not overlaps_avoid(*r)]
    if not cand:
        cand = [r for r in runs if not overlaps_bank(*r) and not overlaps_avoid(*r)]
    if not cand:
        cand = runs
    if not cand:
        return None, None
    best = max(cand, key=lambda r: r[1] - r[0])
    a = (best[0] + 0xFF) & ~0xFF
    if a + size > best[1]:
        a = best[0] + (best[0] & 1)          # fall back to the start of the run
    return a, best


def calls_bytes(target):
    return bytes([0xDA, (target >> 16) & 0xFF, target & 0xFF, (target >> 8) & 0xFF])


def build_stub(ee_write_cpu, tacho=None, persist=True, gauge=True):
    if tacho is None:
        tacho = (4000, 8000, 12000)   # r4 = rpm*4 -> displays 1000/2000/3000
    s = bytearray(STUB)
    if persist:
        if ee_write_cpu is None:
            raise SystemExit("EE_WRITE routine not found - use --no-persist")
        s[OFF_EE_CALLS:OFF_EE_CALLS + 4] = calls_bytes(ee_write_cpu)
    # strip VIN gate
    s[OFF_VIN_GATE:OFF_VIN_GATE + 4] = VIN_GATE_PATCH
    a, b = VIN_BLOCK
    s[a:b] = b"\x00" * (b - a)
    if not persist:
        if s[OFF_NOPERSIST] != 0x2D:
            raise SystemExit("unexpected stub byte at no-persist patch site")
        s[OFF_NOPERSIST] = 0x0D
    if not gauge:
        if s[OFF_GAUGE:OFF_GAUGE + 2] != bytes.fromhex("F3F2"):
            raise SystemExit("unexpected stub bytes at gauge patch site")
        s[OFF_GAUGE:OFF_GAUGE + 2] = GAUGE_OFF_PATCH
    if tacho:
        for dpp, val in zip((0x34, 0x38, 0x3C), tacho):
            o = OFF_TACHO[dpp]
            s[o + 2] = val & 0xFF
            s[o + 3] = (val >> 8) & 0xFF
    return bytes(s)


def stub_magic_present(buf, off):
    return bytes(buf[off:off + 8]) == STUB[0:8]


# ----------------------------------------------------------------------------
# info
# ----------------------------------------------------------------------------
def cmd_info(args):
    buf = bytearray(open(args.file, "rb").read())
    if len(buf) != IMAGE_SIZE:
        raise SystemExit("not a 512 KB EDC15P image: %d bytes" % len(buf))
    sid = sw_id(buf)
    hook, tgt = find_hook(buf)
    ee = find_ee_write(buf)
    banks = bank_info(buf)
    lay = ck.derive_blocks(buf)
    if lay.get("family") is None and lay["complete"]:
        ends = [b["end"] for b in lay["blocks"]]
        for canon in ck.CANON:
            if ends == canon["ends"]:
                lay["family"] = canon["family"]
    bad = ck.verify(buf, lay["blocks"]) if lay["complete"] else []
    info = dict(
        file=os.path.abspath(args.file),
        size=len(buf),
        part=sid["part"],
        sw=sid["sw"],
        hook_file=hook,
        hook_cpu=(hook + FLASH_BASE) if hook is not None else None,
        installed=bool(tgt is not None and stub_magic_present(buf, (tgt - FLASH_BASE) if tgt else -1)),
        call_target=tgt,
        ee_write=ee,
        ee_write_cpu=(ee + FLASH_BASE) if ee else None,
        checksum=dict(complete=lay["complete"], source=lay.get("source"),
                      family=lay.get("family"),
                      ends=[hex(b["end"]) for b in lay["blocks"]],
                      bad=bad),
        codeblocks=banks,
    )
    free = None
    if not info["installed"]:
        a, r = find_free(buf, STUB_LEN, avoid=[(hook, hook + 12)] if hook else [])
        free = dict(offset=a, cpu=a + FLASH_BASE, run=(r[0], r[1]), len=r[1] - r[0])
        info["free_for_stub"] = free

    if args.json:
        print(json.dumps(info, indent=2))
        return

    print("EDC15P image : %s" % info["file"])
    print("  part / SW  : %s  %s" % (sid["part"], sid["sw"]))
    print("  hook site  : %s" % ("0x%06X (CPU 0x%06X)" % (hook, hook + FLASH_BASE) if hook is not None else "NOT FOUND"))
    if info["installed"]:
        print("  multimap   : INSTALLED -> CALLS 0x%06X (stub at file 0x%06X)" % (tgt, tgt - FLASH_BASE))
    print("  EE_WRITE   : %s" % ("0x%06X (CPU)" % (ee + FLASH_BASE) if ee else "not found"))
    if not lay["complete"]:
        print("  checksums  : layout incomplete (%d block(s) self-consistent) - image is not sealed" % len(lay["blocks"]))
    else:
        print("  checksums  : %s family=%s" % ("OK" if not bad else "%d BAD" % len(bad), lay.get("family")))
    print("  codeblocks :")
    for b in banks:
        print("    %s DPP 0x%02X file 0x%06X  fill C3 %5.1f%% FF %5.1f%%  %s  %s" % (
            b["name"], b["dpp"], b["offset"], b["c3_pct"], b["ff_pct"],
            "EMPTY" if b["empty"] else "data ", b["sha1"]))
    if free:
        print("  free space : 0x%06X..0x%06X (0x%X B) -> stub at file 0x%06X / CPU 0x%06X" % (
            free["run"][0], free["run"][1], free["len"], free["offset"], free["cpu"]))


# ----------------------------------------------------------------------------
# boot checksum-verify switch
# ----------------------------------------------------------------------------
def find_ck_verify(buf):
    out = []
    for off in aob_find(buf, CK_VERIFY_SIG, 0x8000, 0x7C000):
        b = buf[off + 4]
        state = "active" if b == CK_VERIFY_ACTIVE else ("deleted" if b == CK_VERIFY_DELETED else "unknown(%02X)" % b)
        out.append((off, state))
    return out


def cmd_ckverify(args):
    buf = bytearray(open(args.file, "rb").read())
    if len(buf) != IMAGE_SIZE:
        raise SystemExit("not a 512 KB EDC15P image")
    hits = find_ck_verify(buf)
    if not hits:
        raise SystemExit("boot checksum-verify switch not found - not an EDC15P image "
                         "or an unsupported layout (for other families seal externally)")
    if args.state:
        for off, st in hits:
            print("0x%06X  boot verify %s" % (off, st))
        return
    target = CK_VERIFY_DELETED if args.delete else CK_VERIFY_ACTIVE
    changed = 0
    for off, _ in hits:
        if buf[off + 4] != target:
            buf[off + 4] = target
            changed += 1
    lay = ck.derive_blocks(buf)
    resealed = 0
    if lay["complete"] and not args.no_reseal:
        resealed = ck.reseal(buf, lay["blocks"])
    open(args.out, "wb").write(buf)
    print("boot checksum-verify switch(es): %s" % ", ".join("0x%06X %s" % h for h in hits))
    print("%s at %d site(s)" % ("deleted" if args.delete else "restored", changed))
    print("checksums resealed: %s" % (("%d block(s)" % resealed) if lay["complete"] and not args.no_reseal else "no"))
    print("output: %s" % os.path.abspath(args.out))


# ----------------------------------------------------------------------------
# immobiliser switch
# ----------------------------------------------------------------------------
def find_immo(buf):
    """Return (offset, state) for every immobiliser switch record in the banks."""
    out = []
    for off in aob_find(buf, IMMO_SIG, 0x40000, 0x7C000):
        b = buf[off + 9]
        out.append((off, "on" if b == IMMO_ON else ("off" if b == IMMO_OFF else "unknown(%02X)" % b)))
    return out


def cmd_immo(args):
    buf = bytearray(open(args.file, "rb").read())
    if len(buf) != IMAGE_SIZE:
        raise SystemExit("not a 512 KB EDC15P image")
    hits = find_immo(buf)
    if not hits:
        raise SystemExit("no immobiliser switch record found - unsupported software version")
    target = IMMO_OFF if args.off else IMMO_ON
    changed = 0
    for off, state in hits:
        if buf[off + 9] != target:
            buf[off + 9] = target
            changed += 1
    lay = ck.derive_blocks(buf)
    resealed = 0
    if lay["complete"] and not args.no_reseal:
        resealed = ck.reseal(buf, lay["blocks"])
    else:
        print("warning: checksum layout incomplete - image left unsealed")
    open(args.out, "wb").write(buf)
    print("immobiliser switch records: %d (%s)" % (len(hits), ", ".join(hex(o) for o, _ in hits)))
    print("switched %s at %d record(s)" % ("off" if args.off else "on", changed))
    print("checksums resealed: %s" % (("%d block(s)" % resealed) if lay["complete"] and not args.no_reseal else "no"))
    print("output: %s" % os.path.abspath(args.out))
    print("WARNING: immo off is for off-road/competition use; the cluster no longer releases the ECU.")


# ----------------------------------------------------------------------------
# install
# ----------------------------------------------------------------------------
def cmd_install(args):
    buf = bytearray(open(args.file, "rb").read())
    if len(buf) != IMAGE_SIZE:
        raise SystemExit("not a 512 KB EDC15P image")
    lay = ck.derive_blocks(buf)
    if not lay["complete"]:
        raise SystemExit("cannot derive a complete checksum layout from this file "
                         "(checksums already broken / unknown family) - refusing to patch")

    hook, tgt = find_hook(buf)
    if hook is None:
        raise SystemExit("hook signature not found - unsupported software version")
    if tgt is not None:
        raise SystemExit("a multimap is already installed on this file (CALLS 0x%06X)" % tgt)

    ee = find_ee_write(buf)
    if ee is None and args.persist:
        print("warning: EE_WRITE routine not found; installing RAM-only (no key-off memory)")
        args.persist = False

    # optional codeblock clone first (before the stub is placed)
    clone_log = []
    if args.clone:
        src_dpp = resolve_source(args.clone, buf)
        clone_log = do_clone(buf, src_dpp, args.to, args.overwrite, args.ensure)

    stub = build_stub((ee + FLASH_BASE) if (ee is not None and args.persist) else None,
                      tacho=args.tacho, persist=args.persist, gauge=args.gauge)
    free, run = find_free(buf, STUB_LEN, avoid=[(hook, hook + 12)])
    if free is None:
        raise SystemExit("no free 0xC3 region large enough (%d B)" % STUB_LEN)

    # sanity: hook bytes still the stock ones
    if bytes(buf[hook:hook + 4]) != bytes.fromhex("0804F094"):
        raise SystemExit("hook site changed unexpectedly - refusing")

    buf[free:free + STUB_LEN] = stub
    target = free + FLASH_BASE
    buf[hook:hook + 4] = calls_bytes(target)

    changed = ck.reseal(buf, lay["blocks"])
    open(args.out, "wb").write(buf)

    sid = sw_id(buf)
    print("installed %s / %s" % (sid["part"], sid["sw"]))
    for l in clone_log:
        print("  " + l)
    print("  stub       : file 0x%06X  CPU 0x%06X  (%d B, VIN gate removed, gauge %s)" % (
        free, target, STUB_LEN, "on" if args.gauge else "off"))
    print("  hook       : file 0x%06X  CALLS 0x%06X (replays 08 04 F0 94)" % (hook, target))
    print("  EE_WRITE   : %s" % ("0x%06X" % (ee + FLASH_BASE) if args.persist else "not used (RAM only)"))
    if args.persist:
        print("  EEPROM     : byte 0x%02X (reserved free byte on all EDC15 ECUs), mirror 0xC820"
              % EEPROM_SLOT)
    print("  checksums  : resealed %d block(s) of %d" % (changed, len(lay["blocks"])))
    print("  output     : %s" % os.path.abspath(args.out))
    print("  NEXT       : bench-test before road use. Map order after install is the EEPROM")
    print("               byte 0x20; with no saved value the ECU keeps its stock codeblock.")


# ----------------------------------------------------------------------------
# clone
# ----------------------------------------------------------------------------
def resolve_source(src, buf):
    if src in ("stock", "start", "own"):
        return 0x3C
    if src.lower() in ("manual", "auto", "automatic", "4x4"):
        # Conventional VAG EDC15P slot names. This mapping is a convention, not a
        # per-file fact: the bank each gearbox variant lives in is set by the car's
        # coding, so 'stock' (the bank the ECU boots on) is the trustworthy source.
        return {"manual": 0x34, "auto": 0x3C, "automatic": 0x3C, "4x4": 0x38}[src.lower()]
    v = int(src, 0)
    if v in BY_DPP:
        return v
    if v in (1, 2, 3):
        return (0x3C, 0x34, 0x38)[v - 1]
    raise SystemExit("unknown source codeblock %r (use stock/34/38/3c or 1/2/3)" % src)


def do_clone(buf, src_dpp, to, overwrite, ensure=None):
    log = []
    src_name, src_off = BY_DPP[src_dpp]
    if bank_empty(buf, src_off):
        raise SystemExit("source codeblock %s (DPP 0x%02X) is empty" % (src_name, src_dpp))
    if to in (None, "all"):
        targets = [d for d in (0x34, 0x38, 0x3C) if d != src_dpp]
    else:
        targets = []
        for t in to.split(","):
            d = 0x3C if t.strip() in ("stock", "start", "own") else int(t, 0)
            if d in BY_DPP and d != src_dpp:
                targets.append(d)
    if ensure:
        # only fill empty slots until `ensure` populated codeblocks exist
        banks = bank_info(buf)
        populated = sum(1 for b in banks if not b["empty"])
        room = max(0, ensure - populated)
        targets = [d for d in targets if bank_empty(buf, BY_DPP[d][1])][:room]
        log.append("ensure %d: %d populated, filling %d empty slot(s)" % (ensure, populated, len(targets)))
    if not targets:
        log.append("nothing to clone")
        return log
    for d in targets:
        off = BY_DPP[d][1]
        if not bank_empty(buf, off):
            if not overwrite:
                raise SystemExit("target codeblock DPP 0x%02X (file 0x%06X) holds data - "
                                 "pass --overwrite to replace it" % (d, off))
            log.append("OVERWRITE cb DPP 0x%02X (file 0x%06X) with %s" % (d, off, src_name))
        else:
            log.append("fill empty cb DPP 0x%02X (file 0x%06X) with %s" % (d, off, src_name))
        buf[off:off + BANK_LEN] = buf[src_off:src_off + BANK_LEN]
    return log


def cmd_clone(args):
    buf = bytearray(open(args.file, "rb").read())
    lay = ck.derive_blocks(buf)
    if not lay["complete"]:
        raise SystemExit("cannot derive checksum layout - refusing")
    src = resolve_source(args.src, buf)
    log = do_clone(buf, src, args.to, args.overwrite, args.ensure)
    for l in log:
        print("  " + l)
    changed = ck.reseal(buf, lay["blocks"])
    open(args.out, "wb").write(buf)
    print("  checksums resealed (%d block(s) changed)" % changed)
    print("  output: %s" % os.path.abspath(args.out))




# ----------------------------------------------------------------------------
# strip-vin: remove the lock from an already installed multimap stub
# ----------------------------------------------------------------------------
def cmd_strip_vin(args):
    buf = bytearray(open(args.file, "rb").read())
    hook, tgt = find_hook(buf)
    if tgt is None:
        raise SystemExit("no multimap CALLS found on this image")
    stub = tgt - FLASH_BASE
    if not stub_magic_present(buf, stub):
        raise SystemExit("CALLS points to 0x%06X but no stub signature there" % tgt)
    if buf[stub + OFF_VIN_GATE:stub + OFF_VIN_GATE + 4] == VIN_GATE_PATCH:
        print("VIN gate already removed")
    else:
        buf[stub + OFF_VIN_GATE:stub + OFF_VIN_GATE + 4] = VIN_GATE_PATCH
        print("VIN gate removed at file 0x%06X" % (stub + OFF_VIN_GATE))
    a, b = VIN_BLOCK
    if any(buf[stub + a:stub + b]):
        buf[stub + a:stub + b] = b"\x00" * (b - a)
        print("VIN compare block neutralised (0x%X bytes at stub+0x%X)" % (b - a, a))
    lay = ck.derive_blocks(buf)
    if lay["complete"] and not args.no_reseal:
        print("checksums resealed (%d blocks)" % ck.reseal(buf, lay["blocks"]))
    else:
        print("checksum layout incomplete - image left unsealed (bench/verify-off image)")
    open(args.out, "wb").write(buf)
    print("output: %s" % os.path.abspath(args.out))


# ----------------------------------------------------------------------------
# verify
# ----------------------------------------------------------------------------
def cmd_verify(args):
    buf = bytearray(open(args.file, "rb").read())
    lay = ck.derive_blocks(buf)
    bad = ck.verify(buf, lay["blocks"]) if lay["complete"] else []
    hook, tgt = find_hook(buf)
    patch_ok = True
    print("file      : %s" % os.path.abspath(args.file))
    ckv = find_ck_verify(buf)
    if not lay["complete"]:
        print("checksums : INCOMPLETE - image is not sealed (%d self-consistent block(s)); "
              "bench / checksum-verify-off image" % len(lay["blocks"]))
        sealed = False
    else:
        print("checksums : %s" % ("OK (%d blocks)" % len(lay["blocks"]) if not bad else "BAD %s" % bad))
        sealed = not bad
    if ckv:
        print("boot verify: %s" % ", ".join("0x%06X %s" % h for h in ckv))
        if any(st == "deleted" for _, st in ckv):
            sealed = True
    if tgt is not None:
        stub_off = tgt - FLASH_BASE
        magic = stub_magic_present(buf, stub_off)
        print("multimap  : CALLS 0x%06X -> file 0x%06X, stub magic %s" % (tgt, stub_off, "OK" if magic else "MISSING"))
        patch_ok &= magic
        vin_gate = bytes(buf[stub_off + OFF_VIN_GATE:stub_off + OFF_VIN_GATE + 4])
        print("VIN gate  : %s" % ("removed" if vin_gate == VIN_GATE_PATCH else "PRESENT (%s)" % vin_gate.hex()))
        patch_ok &= vin_gate == VIN_GATE_PATCH
    else:
        print("multimap  : not installed")
    ok = sealed and patch_ok
    if ok:
        print("result    : FLASH-READY")
        sys.exit(0)
    if tgt is not None and patch_ok and not sealed:
        print("result    : PATCH OK, NOT SEALED (donor / checksum-verify-off image)")
        sys.exit(2)
    print("result    : NOT READY")
    sys.exit(1)


# ----------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser(description="EDC15P universal multimap installer")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("info")
    p.add_argument("file")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_info)

    p = sub.add_parser("install")
    p.add_argument("file")
    p.add_argument("out")
    p.add_argument("--persist", dest="persist", action="store_true", default=True,
                   help="save the active map to EEPROM byte 0x20 (default)")
    p.add_argument("--no-persist", dest="persist", action="store_false",
                   help="RAM-only: no EEPROM write, map selection reverts at key-off "
                        "(use for a first bench check)")
    p.add_argument("--clone", metavar="SRC",
                   help="clone codeblock SRC (stock|34|38|3c) before installing")
    p.add_argument("--to", metavar="LIST", default="all",
                   help="clone targets: all (default) or comma list of 34,38,3c")
    p.add_argument("--ensure", type=int, metavar="N",
                   help="only fill empty codeblocks until N are populated")
    p.add_argument("--overwrite", action="store_true",
                   help="allow cloning over a populated codeblock")
    p.add_argument("--no-gauge", dest="gauge", action="store_false", default=True,
                   help="disable the clutch+CANCEL rpm/IAT/boost toggle (tacho stays rpm)")
    p.add_argument("--tacho", metavar="A,B,C",
                   help="raw r4 value, rpm*4 (default 4000,8000,12000 = displays 1000/2000/3000)")
    p.set_defaults(func=cmd_install)

    p = sub.add_parser("clone")
    p.add_argument("file")
    p.add_argument("out")
    p.add_argument("--from", dest="src", required=True, metavar="SRC")
    p.add_argument("--to", default="all", metavar="LIST")
    p.add_argument("--ensure", type=int)
    p.add_argument("--overwrite", action="store_true")
    p.set_defaults(func=cmd_clone)

    p = sub.add_parser("ckverify")
    p.add_argument("file")
    p.add_argument("out", nargs="?")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--delete", action="store_true", help="disable the boot checksum verification")
    g.add_argument("--restore", dest="delete", action="store_false", help="restore the boot checksum verification")
    g.add_argument("--state", action="store_true", help="only report the current state")
    p.add_argument("--no-reseal", action="store_true")
    p.set_defaults(func=cmd_ckverify)

    p = sub.add_parser("immo")
    p.add_argument("file")
    p.add_argument("out")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--off", dest="off", action="store_true", help="switch the immobiliser off (0x01 -> 0xFF)")
    g.add_argument("--on", dest="off", action="store_false", help="restore the immobiliser (0xFF -> 0x01)")
    p.add_argument("--no-reseal", action="store_true", help="leave the checksums untouched")
    p.set_defaults(func=cmd_immo)

    p = sub.add_parser("strip-vin")
    p.add_argument("file")
    p.add_argument("out")
    p.add_argument("--no-reseal", action="store_true")
    p.set_defaults(func=cmd_strip_vin)

    p = sub.add_parser("verify")
    p.add_argument("file")
    p.set_defaults(func=cmd_verify)

    args = ap.parse_args()
    if getattr(args, "tacho", None):
        args.tacho = [int(x, 0) for x in args.tacho.split(",")]
    args.func(args)


if __name__ == "__main__":
    main()
