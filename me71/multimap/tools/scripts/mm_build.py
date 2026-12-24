#!/usr/bin/env python3
"""mm_build.py - build a 3-bank ME7.1 multimap image (WP3, baked bank selection).

Banks (from banks.json):
  1 = stock calibration stays at 0x810000 (delta 0x00)
  2 = cal block of the Vendor Stage1 at 0x888000 (delta 0x1E)
  3 = cal block of the car-read Stage1 at 0x898000 (delta 0x22)

Hooks (derived from analysis/hookmap_4B0907551G.json):
  42 near sites: `mov dpp0,#0x204` / `mov dpp1,#0x205` -> CALLS near stub
  24 far helpers: 4 displaced bytes -> per-site stub that replays them,
                  adds the delta to r13 (the EXTP page register) and returns

The delta is baked per output file. `--delta 0` produces the "hooks installed but
neutral" image that must behave exactly like stock.

Usage:
  python mm_build.py --master <bin> --bank2 <bin> --bank3 <bin> --delta 0x1E --out out.bin
"""
import argparse
import json
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CPU = 0x800000
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # ...\multimap\tools
ROOT = os.path.dirname(HERE)                                        # ...\multimap
CAL_FILE_START, CAL_FILE_END = 0x10000, 0x20000      # source block inside a tune file
BPAGE1, BPAGE2, BPAGE3 = 0x810000, 0x888000, 0x898000

STUB_NEAR = 0x8A9000
STUB_NEAR_D1 = 0x8A9020
STUB_FAR_BASE = 0x8AA000
STUB_FAR_STRIDE = 0x20

# S_fgrhs (cruise main switch, stalk) = bit 15 of this RAM word, per
# definition/4B0907551G-350241.ecu.  Rate: 1 when the switch is ON.
SWITCH_WORD = 0xFD7E
SWITCH_BIT = 15

# B_mil ("MIL-Ansteuerung") = bit 13 of this RAM word, same definition.
LAMP_WORD = 0xFD1C
LAMP_BIT = 13

# --- MIL driver (modelled on phila_dot's routine, adapted to this image) ------
# Hook: the entry of the input-mirror block at CPU 0x85C81C (called once per
# main-task pass from 0x800E60 and 0x8010B2).  Its first instruction is a 4-byte
# bmov, so the CALLS fits exactly and the stub replays it.
MIL_HOOK = 0x85C81C
MIL_STUB = 0x8AC000
# State lives at the top of the 16 KiB external RAM (DPP2 = 0xE0, the only value
# this image ever writes to DPP2), same region phila_dot used on the L-box:
# his state block was 0x383F42.. after an identical variable map (his last
# variable 0x383F26, ours 0x383F16).
MIL_MAGIC = 0xBF42        # 0x383F42: 0xA5 once initialised
MIL_PREV = 0xBF43         # 0x383F43: last switch state (0/1)
MIL_PHASE = 0xBF44        # 0x383F44: call counter, word
MIL_LEFT = 0xBF46         # 0x383F46: flashes still to do, word
MIL_LAMP = 0xBF48         # 0x383F48: lamp phase 0=off 1=on, word
MIL_MAGIC_VAL = 0xA5
MIL_DEFAULT_PHASE = 0x40  # calls per half-flash: the block has 2 call sites, so
                          # 0x40 keeps a half-flash near 320 ms even if both call
                          # sites run at 10 ms (tune with --mil-phase)

NEAR_RET = "move the near stub"          # marker, keep readable

def calls(target):
    return bytes([0xDA, (target >> 16) & 0xFF, target & 0xFF, (target >> 8) & 0xFF])

RETS = b"\xDB\x00"

def mov_r_imm(reg, imm):
    return bytes([0xE6, 0xF0 | reg, imm & 0xFF, (imm >> 8) & 0xFF])


def mov_mem_r(reg, addr16):
    # verified against Ghidra's assembler: `mov 0xfe00,r2` -> f6f200fe (0xF0|reg)!
    return bytes([0xF6, 0xF0 | (reg & 0x0F), addr16 & 0xFF, (addr16 >> 8) & 0xFF])


# --- minimal C166 encoders, every one verified against Ghidra's assembler -----
# Byte registers are numbered RL1=2, RH1=3, RL2=4, RH2=5, RL3=6, RH3=7 ... so the
# low byte of word register r3 (RL3) is field 6, NOT 3.  (Caught by disassembling
# the first build: `movb RL3,..` had come out as `movb RH1,..`.)
BYTE_REG = {1: 2, 2: 4, 3: 6, 4: 8, 5: 0x0A, 6: 0x0C, 7: 0x0E}


def _word_code(addr):
    """bit-address operand: (word - 0xFD00)/2 for the 0xFD00-0xFDFF system area."""
    return (addr - 0xFD00) // 2


def movb_rm(reg, addr16):            # movb RLn,mem       F3 fn lo hi
    return bytes([0xF3, 0xF0 | BYTE_REG[reg], addr16 & 0xFF, (addr16 >> 8) & 0xFF])


def movb_mr(addr16, reg):            # movb mem,RLn       F7 fn lo hi
    return bytes([0xF7, 0xF0 | BYTE_REG[reg], addr16 & 0xFF, (addr16 >> 8) & 0xFF])


def movb_ri(reg, imm):               # movb RLn,#imm8     E7 fn imm 00
    return bytes([0xE7, 0xF0 | BYTE_REG[reg], imm & 0xFF, 0x00])


def cmpb_ri(reg, imm):               # cmpb RLn,#imm8     47 fn imm 00
    return bytes([0x47, 0xF0 | BYTE_REG[reg], imm & 0xFF, 0x00])


def mov_rm(reg, addr16):             # mov rn,mem         F2 fn lo hi
    return bytes([0xF2, 0xF0 | reg, addr16 & 0xFF, (addr16 >> 8) & 0xFF])


def mov_mr(addr16, reg):             # mov mem,rn         F6 fn lo hi
    return bytes([0xF6, 0xF0 | reg, addr16 & 0xFF, (addr16 >> 8) & 0xFF])


def mov_ri4(reg, imm):               # mov rn,#imm4       E0 <imm4><reg>  (note order!)
    return bytes([0xE0, ((imm & 0x0F) << 4) | (reg & 0x0F)])


def add_ri4(reg, imm):               # add rn,#imm4       08 <reg><imm>
    return bytes([0x08, ((reg & 0x0F) << 4) | (imm & 0x0F)])


def sub_ri4(reg, imm):               # sub rn,#imm4       28 <reg><imm>
    return bytes([0x28, ((reg & 0x0F) << 4) | (imm & 0x0F)])


def cmp_ri16(reg, imm):              # cmp rn,#data16     46 fn lo hi
    return bytes([0x46, 0xF0 | reg, imm & 0xFF, (imm >> 8) & 0xFF])


def cmp_ri4(reg, imm):               # cmp rn,#imm4       48 <reg><imm>
    return bytes([0x48, ((reg & 0x0F) << 4) | (imm & 0x0F)])


def CC(name):
    return {"UC": 0x0D, "EQ": 0x2D, "NE": 0x3D, "C": 0x8D, "NC": 0x9D,
            "ULE": 0xFD, "UGT": 0xED, "SLT": 0xCD, "SGT": 0xAD}[name]


def bset(addr, bit):                 # bset bitaddr      0F|bit<<4, wordcode
    return bytes([0x0F | ((bit & 0x0F) << 4), _word_code(addr)])


def bclr(addr, bit):                 # bclr bitaddr      0E|bit<<4, wordcode
    return bytes([0x0E | ((bit & 0x0F) << 4), _word_code(addr)])


def push_r(reg):                     # mov [-r0],rn       88 n0
    return bytes([0x88, ((reg & 0x0F) << 4)])


def pop_r(reg):                      # mov rn,[r0+]       98 n0
    return bytes([0x98, ((reg & 0x0F) << 4)])


def build_mil_stub(replay, phase=MIL_DEFAULT_PHASE):
    """State machine: flash once when the switch turns ON (and once at key-on
    with it already on), twice when it turns OFF, and never touch the lamp
    outside a burst.

    Emitted in two passes: every instruction has a fixed length, so a first
    pass records label offsets and a second patches the relative branches.
    """
    code = bytearray()
    fix = []                          # (offset of disp byte, label, base_after_instr, kind)

    def here():
        return len(code)

    def label(name):
        labels[name] = here()

    def jmpr(cc, target):
        fix.append((here() + 1, target, here() + 2))
        code.extend([CC(cc), 0x00])

    def jbit(op, word, bit, target):
        fix.append((here() + 2, target, here() + 4))
        code.extend([op, _word_code(word), 0x00, (bit & 0x0F) << 4])

    labels = {}
    code.extend(replay)               # displaced instruction at the hook site

    code.extend(push_r(2))            # the caller may rely on r2/r3
    code.extend(push_r(3))

    # ---- first call after power-up? --------------------------------------
    code.extend(movb_rm(3, MIL_MAGIC))
    code.extend(cmpb_ri(3, MIL_MAGIC_VAL))
    jmpr("NE", "init")

    # ---- steady state: detect the switch edge ----------------------------
    jbit(0x9A, SWITCH_WORD, SWITCH_BIT, "sw_off")
    code.extend(movb_rm(3, MIL_PREV))
    code.extend(cmpb_ri(3, 0x1))
    jmpr("EQ", "engine")
    code.extend(movb_ri(3, 0x1))
    code.extend(movb_mr(MIL_PREV, 3))
    code.extend(mov_ri4(2, 1))
    code.extend(mov_mr(MIL_LEFT, 2))
    jmpr("UC", "newphase")

    label("sw_off")
    code.extend(movb_rm(3, MIL_PREV))
    code.extend(cmpb_ri(3, 0x0))
    jmpr("EQ", "engine")
    code.extend(movb_ri(3, 0x0))
    code.extend(movb_mr(MIL_PREV, 3))
    code.extend(mov_ri4(2, 2))
    code.extend(mov_mr(MIL_LEFT, 2))

    label("newphase")
    code.extend(mov_ri4(2, 0))
    code.extend(mov_mr(MIL_PHASE, 2))
    jmpr("UC", "engine")

    # ---- initialise the state block --------------------------------------
    label("init")
    code.extend(mov_ri4(2, 0))
    code.extend(mov_mr(MIL_PHASE, 2))
    code.extend(mov_mr(MIL_LAMP, 2))
    code.extend(mov_mr(MIL_LEFT, 2))
    jbit(0x9A, SWITCH_WORD, SWITCH_BIT, "init_off")
    code.extend(movb_ri(3, 0x1))
    code.extend(movb_mr(MIL_PREV, 3))
    code.extend(mov_ri4(2, 1))
    code.extend(mov_mr(MIL_LEFT, 2))
    jmpr("UC", "magic")

    label("init_off")
    code.extend(movb_ri(3, 0x0))
    code.extend(movb_mr(MIL_PREV, 3))

    label("magic")
    code.extend(movb_ri(3, MIL_MAGIC_VAL))
    code.extend(movb_mr(MIL_MAGIC, 3))
    jmpr("UC", "engine")

    # ---- the flash engine -------------------------------------------------
    label("engine")
    code.extend(mov_rm(2, MIL_LEFT))
    code.extend(cmp_ri4(2, 0))
    jmpr("EQ", "done")
    code.extend(mov_rm(3, MIL_PHASE))
    code.extend(add_ri4(3, 1))
    code.extend(mov_mr(MIL_PHASE, 3))
    code.extend(cmp_ri16(3, phase))
    jmpr("C", "done")                 # phase < phase -> keep waiting
    code.extend(mov_ri4(3, 0))
    code.extend(mov_mr(MIL_PHASE, 3))
    code.extend(mov_rm(2, MIL_LAMP))
    code.extend(cmp_ri4(2, 0))
    jmpr("NE", "lamp_off")
    code.extend(mov_ri4(2, 1))
    code.extend(mov_mr(MIL_LAMP, 2))
    code.extend(bset(LAMP_WORD, LAMP_BIT))
    jmpr("UC", "done")

    label("lamp_off")
    code.extend(mov_ri4(2, 0))
    code.extend(mov_mr(MIL_LAMP, 2))
    code.extend(bclr(LAMP_WORD, LAMP_BIT))
    code.extend(mov_rm(2, MIL_LEFT))
    code.extend(sub_ri4(2, 1))
    code.extend(mov_mr(MIL_LEFT, 2))

    label("done")
    code.extend(pop_r(3))
    code.extend(pop_r(2))
    code.extend(RETS)

    # ---- patch the relative branches -------------------------------------
    for off, tgt, base in fix:
        if tgt not in labels:
            raise SystemExit("mil stub: unknown label %r" % (tgt,))
        disp = (labels[tgt] - base) // 2
        if not -128 <= disp <= 127:
            raise SystemExit("mil stub: branch out of range to %r" % (tgt,))
        code[off] = disp & 0xFF
    return bytes(code)


def install_mil(img, replay, phase=MIL_DEFAULT_PHASE, hook=MIL_HOOK, stub=MIL_STUB):
    """CALLS into the driver at the hook site, stub in free flash."""
    body = build_mil_stub(replay, phase)
    img[stub - CPU:stub - CPU + len(body)] = body
    img[hook - CPU:hook - CPU + 4] = calls(stub)
    return len(body)


def page_imm(op2, page):
    """`mov <page target>,#page` in the 4-byte immediate form used by the image:
       0x00/0x01 = DPP0/DPP1 (SFR 0xFE00/0xFE02), 0xF0|n = general register rN."""
    return bytes([0xE6, op2, page & 0xFF, (page >> 8) & 0xFF])


CAL_PAGES = (0x0204, 0x0205, 0x0206, 0x0207)


def scan_page_literals(img):
    """Every calibration page constant of the four measured conventions.

    Only these combinations occur in the image, and only these are redirected:
      op2 0x00, page 0x204    mov DPP0,#0x204   (near half, lower 16 KiB)   37x
      op2 0x01, page 0x205    mov DPP1,#0x205   (near half, upper 16 KiB)    5x
      op2 0xFD, page 0x206|207 mov r13,#page    (far half, EXTP page)      479x
      op2 0xFF, page 0x206|207 mov r15,#page    (far half, axis EXTP page)  58x

    Deliberately NOT touched:
      * r12 / r14 - those hold *offsets*, not pages;
      * r4/r5 and r8/r9 - the checksum walker's absolute pointers; shifting
        them would make the ECU verify bank N against bank 1 values;
      * r15 / r3 / r7 / r9 loaded with 0x204/0x205 - constants, not pages
        (no EXTP and no pointer pair follows).
    """
    out = []
    lim = min(len(img), 0x90000)
    for i in range(0, lim - 4, 2):
        if img[i] != 0xE6:
            continue
        op2 = img[i + 1]
        page = img[i + 2] | (img[i + 3] << 8)
        if (op2 == 0x00 and page == 0x204) or (op2 == 0x01 and page == 0x205) \
                or (op2 in (0xFD, 0xFF) and page in (0x206, 0x207)):
            out.append((i, op2, page))
    return out

def add_r_r(dst, src):
    return bytes([0x00, ((dst & 0x0F) << 4) | (src & 0x0F)])

def load_far_targets(path):
    d = json.load(open(path))
    return [int(k, 16) for k in d["far"]["targets"]], [int(x, 16) for x in d["near"]["dpp0_0x204"]], \
           [int(x, 16) for x in d["near"]["dpp1_0x205"]]


def load_far_regs(path, targets):
    """Which page registers each far helper consumes.

    Measured (tools/scripts/mm_audit_far.py): 20 of the 24 helpers take the
    offset in r12 and the page in r13; 0x8045CA / 0x80463E / 0x8046B2 / 0x80474E
    additionally take an *axis* pointer in r14/r15, so their stub must shift r15
    as well - otherwise the table would come from the selected bank while its
    breakpoints came from bank 1.
    """
    regs = {}
    if path and os.path.exists(path):
        d = json.load(open(path))
        for k, v in d.items():
            regs[int(k, 16)] = [int(x[1:]) for x in v["regs"]]
    for t in targets:
        regs.setdefault(t, [13])
    return regs

def parse_dump(path):
    """address -> (length, text) for the helpers dump."""
    ins = {}
    for ln in open(path, encoding="utf-8", errors="replace"):
        ln = ln.strip()
        if not ln or ln.startswith(";") or "-" in ln[:8]:
            continue
        parts = ln.split(None, 1)
        if len(parts) != 2 or len(parts[0]) != 6:
            continue
        try:
            addr = int(parts[0], 16)
        except ValueError:
            continue
        rest = parts[1]
        toks = rest.split("  ")
        byt = toks[0].split()
        if not byt or any(len(b) != 2 for b in byt):
            continue
        try:
            n = len(bytes(int(b, 16) for b in byt))
        except ValueError:
            continue
        text = rest[len(toks[0]):].strip()
        ins[addr] = (n, text, bytes(int(b, 16) for b in byt))
    return ins

FORBIDDEN = ("jmpr", "jmps", "jbc", "jbs", "jb ", "jnb", "calls", "rets", "reti", "jmpa", "calle")

def pick_insertion(ins, target):
    """first 4-byte boundary holding two complete, self-contained 2-byte instructions."""
    a = target
    for _ in range(24):
        cur = ins.get(a)
        if cur is None:
            return None
        n1, t1, b1 = cur
        nxt = ins.get(a + n1)
        if nxt is None:
            return None
        n2, t2, b2 = nxt
        pair = (t1, t2)
        bad = any(any(f in t.lower() for f in FORBIDDEN) for t in pair)
        if n1 == 2 and n2 == 2 and not bad and not pair[1].lower().startswith("extp"):
            return a, b1 + b2
        a += n1
    return None

def mov_r_mem(reg, addr16):
    """mov rN,[mem] - F2 <0xF0|reg> <lo> <hi>. Verified with AsmStub:
    `mov r2,0xFD7E` -> f2f27efd. Stock code reads IRAM the same way (5 sites)."""
    return bytes([0xF2, 0xF0 | (reg & 0x0F), addr16 & 0xFF, (addr16 >> 8) & 0xFF])


def cmp_r_zero(reg):
    """cmp rN,#0 - 4-bit immediate form. `cmp r2,#0` -> 4820 (AsmStub)."""
    return bytes([0x48, ((reg & 0x0F) << 4) | 0x00])


def jmpr_slt(target, next_addr):
    """jmpr cc_SLT,<target> - CD <disp>, displacement in words from next_addr.
    `jmpr cc_SLT,0x8aa100` assembled at 0x8aa012 -> cd76 (AsmStub)."""
    disp = ((target - next_addr) // 2) & 0xFF
    return bytes([0xCD, disp])


def jnb_switch(target, next_addr):
    """jnb 0xFD7E.15,<target> - jump when the cruise main switch is OFF.

    Bit addressing on the C167 works on the physical system area (IRAM
    0xFD00-0xFDFF, SFR 0xFE00-0xFFFF), so it does NOT go through a DPP - unlike
    the `mov r2,[0xFD7E]` mem form, which is DPP3-relative. That is why the bit
    form is used for the selector.

    Byte 1..3 for (word 0xFD7E, bit 15) are 3F <rel> F0, confirmed with
    Ghidra's assembler: `jnb 0xfd7e.15,0x8aa100` -> 9a3f7ef0 (rel in words from
    the end of the instruction).
    """
    disp = ((target - next_addr) // 2) & 0xFF
    return bytes([0x9A, 0x3F, disp, 0xF0])


def sel2_far_stub(displaced, delta_on, regs, delta_off=0):
    """Switchable far stub: replay the displaced bytes, then select the page.

      0  displaced instructions (4)
      4  jnb 0xFD7E.15,off_path  switch OFF -> off path
      8  mov r1,#delta_on        switch ON  -> bank selected by --delta
     12  add r13,r1 [add r15,r1]
     ..  rets
      .. off_path: [mov r1,#delta_off ; add ..] rets

    With delta_off == 0 the OFF path keeps the stock page untouched (stock vs
    tune). With a non-zero delta_off both switch positions select a bank (tune
    vs tune), which is what "only the two Stage1 files" needs.
    """
    on_span = 4 + 4 + 2 * len(regs) + 2          # jnb + mov + adds + rets
    off_path = 4 + on_span
    b = bytearray(displaced)
    b += jnb_switch(off_path, len(b) + 4)
    b += mov_r_imm(1, delta_on)
    for r in regs:
        b += add_r_r(r, 1)
    b += RETS
    assert len(b) == off_path, (len(b), off_path)
    if delta_off:
        b += mov_r_imm(1, delta_off)
        for r in regs:
            b += add_r_r(r, 1)
    b += RETS
    return bytes(b)


def sel2_near_stub(op2, page, delta_on, delta_off=0):
    """Switchable near stub: DPP0/DPP1 points at the page chosen by the switch.

      0  jnb 0xFD7E.15,10      OFF -> second page
      4  mov 0xfe00,#page+on ; rets
     10  mov 0xfe00,#page+off ; rets
    """
    b = bytearray()
    b += jnb_switch(10, len(b) + 4)
    b += page_imm(op2, page + delta_on)
    b += RETS
    assert len(b) == 10, len(b)
    b += page_imm(op2, page + delta_off)
    b += RETS
    return bytes(b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--master", required=True)
    ap.add_argument("--bank2", required=True)
    ap.add_argument("--bank3", required=True)
    ap.add_argument("--map", default=os.path.join(ROOT, "analysis", "hookmap_4B0907551G.json"))
    ap.add_argument("--disasm", default=os.path.join(ROOT, "analysis", "helpers_disasm.txt"))
    ap.add_argument("--far-regs", default=os.path.join(ROOT, "analysis", "far_regs.json"),
                    help="per-helper page registers (mm_audit_far.py)")
    ap.add_argument("--delta", default="0x0",
                    help="page delta selected when the switch is ON (or the only delta in lit mode)")
    ap.add_argument("--off-delta", default="0x0",
                    help="page delta selected when the switch is OFF (sel2); 0 = stock page")
    ap.add_argument("--mode", choices=("lit", "stub", "sel2"), default="lit",
                    help="lit = rewrite the compiler's page constants (baked bank); "
                         "sel2 = cruise main switch selects stock/bank (level selector); "
                         "stub = stubs that add a fixed delta (WP4 building block)")
    ap.add_argument("--seal-map", default=os.path.join(ROOT, "out", "checksums.json"),
                    help="checksum map JSON; the image is sealed with it before writing")
    ap.add_argument("--no-seal", action="store_true")
    ap.add_argument("--no-banks", action="store_true", help="experiment: skip the bank clones")
    ap.add_argument("--no-redirect", action="store_true", help="experiment: skip the page rewrites")
    ap.add_argument("--mil", action="store_true",
                    help="add the MIL driver: 1 flash when the switch goes ON, 2 when it goes OFF")
    ap.add_argument("--mil-phase", default=hex(MIL_DEFAULT_PHASE),
                    help="calls per half-flash (tune to the task rate)")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    delta = int(args.delta, 16)
    off_delta = int(args.off_delta, 16)
    # every page delta must land exactly on a bank slot: (0x204+delta)<<14 == bank base
    for tag, d in (("--delta", delta), ("--off-delta", off_delta)):
        target_base = (0x204 + d) << 14
        if target_base not in (BPAGE1, BPAGE2, BPAGE3):
            raise SystemExit(f"{tag} 0x{d:X} maps page 0x204 to 0x{target_base:06X}, "
                             f"which is not a bank slot")
    if off_delta and off_delta == delta:
        raise SystemExit("--delta and --off-delta select the same bank (nothing to switch)")
    img = bytearray(open(args.master, "rb").read())
    b2 = open(args.bank2, "rb").read()
    b3 = open(args.bank3, "rb").read()
    for nm, b in (("bank2", b2), ("bank3", b3)):
        if len(b) != 0x100000:
            raise SystemExit(f"{nm}: size 0x{len(b):X}")

    far, near0, near1 = load_far_targets(args.map)
    far_regs = load_far_regs(args.far_regs, far)
    ins = parse_dump(args.disasm)
    log = []

    # ---- banks -------------------------------------------------------------
    if args.no_banks:
        log.append("banks: SKIPPED (--no-banks)")
    else:
        img[BPAGE2 - CPU:BPAGE2 - CPU + 0x10000] = b2[CAL_FILE_START:CAL_FILE_END]
        img[BPAGE3 - CPU:BPAGE3 - CPU + 0x10000] = b3[CAL_FILE_START:CAL_FILE_END]
        log.append(f"banks: 0x{BPAGE2:06X} <- bank2 cal, 0x{BPAGE3:06X} <- bank3 cal")

    # ---- page redirection --------------------------------------------------
    # Two mechanisms, because they answer different questions:
    #
    #   lit  (default) rewrite the compiler's own page constants in place.
    #        `mov 0xfe00,#0x204` -> #0x204+delta, `mov r13,#0x206` -> #0x206+delta.
    #        4 bytes to 4 bytes, no code inserted, no register side effects,
    #        idempotent by construction. This is what a baked bank switch needs.
    #
    #   stub (WP4, runtime switching) insert CALLS stubs so a RAM value can be
    #        added at run time. Correct encodings: `mov 0xfe00,#imm` (E6 0n),
    #        `mov r1,#delta ; add rN,r1` (E6 F1 / 00 Dn).
    if args.mode == "lit":
        ned = 0
        if args.no_redirect:
            log.append("lit: SKIPPED (--no-redirect)")
        else:
            for i, op2, page in scan_page_literals(img):
                img[i:i + 4] = bytes([0xE6, op2, (page + delta) & 0xFF,
                                      ((page + delta) >> 8) & 0xFF])
                ned += 1
            log.append(f"lit: {ned} page constants rewritten (+0x{delta:X}); no code inserted")
    else:
        if args.mode == "sel2":
            near = sel2_near_stub(0x00, 0x0204, delta, off_delta)
            near_d1 = sel2_near_stub(0x01, 0x0205, delta, off_delta)
            log.append(f"selector: S_fgrhs (0x{SWITCH_WORD:04X}.15) "
                       f"ON -> page 0x{0x204 + delta:03X} (+0x{delta:X}), "
                       f"OFF -> {'stock page 0x204' if not off_delta else 'page 0x%03X (+0x%X)' % (0x204 + off_delta, off_delta)}")
        else:
            near = page_imm(0x00, 0x0204 + delta) + page_imm(0x01, 0x0205 + delta) + RETS
            near_d1 = page_imm(0x01, 0x0205 + delta) + RETS
        img[STUB_NEAR - CPU:STUB_NEAR - CPU + len(near)] = near
        img[STUB_NEAR_D1 - CPU:STUB_NEAR_D1 - CPU + len(near_d1)] = near_d1
        log.append(f"near stub {len(near)} B @ 0x{STUB_NEAR:06X}, dpp1 stub {len(near_d1)} B")

        far_ok, far_bad = 0, []
        for i, tgt in enumerate(sorted(far)):
            pick = pick_insertion(ins, tgt)
            if pick is None:
                far_bad.append(tgt)
                continue
            site, orig = pick
            stub = STUB_FAR_BASE + i * STUB_FAR_STRIDE
            if args.mode == "sel2":
                body = bytearray(sel2_far_stub(orig, delta, far_regs.get(tgt, [13]), off_delta))
            else:
                body = bytearray(orig)
                body += mov_r_imm(1, delta)
                for r in far_regs.get(tgt, [13]):
                    body += add_r_r(r, 1)
                body += RETS
            if len(body) > STUB_FAR_STRIDE:
                far_bad.append(tgt)
                continue
            img[stub - CPU:stub - CPU + len(body)] = body
            img[site - CPU:site - CPU + 4] = calls(stub)
            far_ok += 1
        log.append(f"far hooks: {far_ok}/{len(far)} installed" +
                   (f", FAILED {[hex(x) for x in far_bad]}" if far_bad else ""))
        extra_regs = ["%s=%s" % (hex(t), "+".join("r%d" % r for r in far_regs[t]))
                      for t in sorted(far) if far_regs.get(t) != [13]]
        log.append("far page regs: " + (", ".join(extra_regs) if extra_regs else "all r13"))

        for a in near0:
            img[a - CPU:a - CPU + 4] = calls(STUB_NEAR)
        for a in near1:
            img[a - CPU:a - CPU + 4] = calls(STUB_NEAR_D1)
        log.append(f"near hooks: {len(near0)} dpp0 + {len(near1)} dpp1")

    # ---- MIL driver ---------------------------------------------------------
    if args.mil:
        replay = bytes(img[MIL_HOOK - CPU:MIL_HOOK - CPU + 4])
        n = install_mil(img, replay, int(args.mil_phase, 16))
        log.append(f"MIL driver: {n} B stub @ 0x{MIL_STUB:06X}, hooked at 0x{MIL_HOOK:06X} "
                   f"(replayed {' '.join('%02X' % b for b in replay)}), phase 0x{int(args.mil_phase,16):X}")

    # ---- seal --------------------------------------------------------------
    # me7sum cannot do this: the cloned calibration block duplicates the checksum
    # descriptor tables that live inside 0x810000-0x81FFFF, so its pattern search
    # finds two candidates and gives up ("UNDEFINED"). mm_seal uses the record map
    # taken from the unmodified master instead - see mm_seal.py.
    if args.no_seal:
        log.append("seal: SKIPPED (--no-seal) - image is NOT runnable")
    else:
        import mm_seal
        recs, _meta = mm_seal.load_map(args.seal_map)
        passes, bad = mm_seal.seal(img, recs)
        if bad:
            for b in bad:
                log.append("SEAL FAILED %s" % (b,))
            print("\n".join(log))
            return 1
        log.append(f"seal: {len(recs)} checksum records verified ({passes} passes)")

    open(args.out, "wb").write(img)
    log.append(f"wrote {args.out} (delta 0x{delta:04X}, bank {1 if delta==0 else 2 if delta==0x1E else 3})")
    print("\n".join(log))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
