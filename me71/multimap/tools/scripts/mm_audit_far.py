#!/usr/bin/env python3
"""mm_audit_far.py - census of the far (EXTP page register) addressing path.

The multimap redirects calibration reads by moving the page constant that the
compiler loaded before a table access.  That only works if every far access is
covered, so this tool enumerates the whole path from the image:

  1. EXTP page-register histogram        (which registers ever carry a page)
  2. literal page loads 0x204..0x207     (which register gets which cal page)
  3. pointer pairs (r12,r13) and (r14,r15) with a following CALLS
  4. per-helper page register(s)         -> analysis/far_regs.json
  5. call sites whose page register is not set nearby (inherited) and the
     hazard of two helper calls sharing one page load (double shift)

Findings on 4B0907551G (master 2a4202b8): 20 of the 24 helpers take the offset
in r12 / page in r13, but 0x8045CA, 0x80463E, 0x8046B2 and 0x80474E take the
*yaxis* pointer in r14/r15.  A stub that only shifts r13 therefore leaves the
axis read on bank 1 - the table would come from bank N and its breakpoints from
bank 1.  Hence per-helper shift sets instead of one global "add r13".

Usage: python mm_audit_far.py [--json]
"""
import collections
import json
import os
import struct
import sys

CPU = 0x800000
CAL_PAGES = (0x204, 0x205, 0x206, 0x207)
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HERE)


def u16(b, i):
    return struct.unpack_from("<H", b, i)[0]


def calls_target(b, i):
    """CALLS = DA <seg> <lo> <hi>."""
    return (b[i + 1] << 16) | (b[i + 2] | (b[i + 3] << 8))


def census(path, hookmap):
    b = open(path, "rb").read()
    lim = min(len(b), 0x90000)
    targets = sorted(int(k, 16) for k in hookmap["far"]["targets"])

    extp = collections.Counter()
    for i in range(0, lim - 2, 2):
        if b[i] == 0xDC and (b[i + 1] & 0xF0) == 0x40:
            extp[b[i + 1] & 0x0F] += 1

    lit = collections.Counter()
    lits = []
    for i in range(0, lim - 4, 2):
        if b[i] in (0xE6, 0xF2) and (b[i + 1] & 0xF0) == 0xF0:
            v = u16(b, i + 2)
            if v in CAL_PAGES:
                lit[(b[i + 1] & 0x0F, v)] += 1
                lits.append((i, b[i + 1] & 0x0F, v))

    # pointer pairs, both conventions
    def pairs(lo_reg, pg_reg):
        lows, pages = [], {}
        for i in range(0, lim - 4, 2):
            if b[i] == 0xE6 and b[i + 1] == (0xF0 | lo_reg):
                lows.append((i, u16(b, i + 2)))
            elif b[i] == 0xE6 and b[i + 1] == (0xF0 | pg_reg):
                pages[i] = u16(b, i + 2)
        out = []
        for off, lo in lows:
            for d in range(2, 22, 2):
                j = off + d
                if j in pages and pages[j] in CAL_PAGES[2:]:
                    phys = (pages[j] << 14) | (lo & 0x3FFF)
                    tgt = None
                    for e in range(2, 18, 2):
                        k = j + e
                        if k + 3 < len(b) and b[k] == 0xDA:
                            tgt = calls_target(b, k)
                            break
                    out.append({"load": off, "lo": lo, "page": pages[j],
                                "phys": phys, "call": tgt})
                    break
        return out

    p1213 = pairs(12, 13)
    p1415 = pairs(14, 15)
    per_helper = collections.defaultdict(lambda: {"r13": 0, "r15": 0})
    for p in p1213:
        per_helper[p["call"]]["r13"] += 1
    for p in p1415:
        per_helper[p["call"]]["r15"] += 1

    regs = {}
    unknown = []
    for t in targets:
        h = per_helper.get(t, {"r13": 0, "r15": 0})
        r = [13] + ([15] if h["r15"] else [])
        regs[hex(t)] = {"regs": ["r%d" % x for x in r], "callers_r13": h["r13"],
                        "callers_r15": h["r15"]}
        if not h["r13"] and not h["r15"]:
            unknown.append(hex(t))

    # call sites whose page register is not set within 26 bytes (inherited)
    sites = collections.defaultdict(list)
    for i in range(0, lim - 4, 2):
        if b[i] == 0xDA:
            t = calls_target(b, i)
            if t in targets:
                sites[t].append(i)
    inherited = []
    for t, ss in sites.items():
        for o in ss:
            ok = False
            for d in range(2, 26, 2):
                j = o - d
                if j >= 0 and b[j] == 0xE6 and b[j + 1] in (0xFD, 0xFF):
                    ok = True
                    break
            if not ok:
                inherited.append({"call": CPU + o, "helper": t})

    # double-shift hazard: two helper calls sharing one page load
    shared = collections.Counter(p["load"] for p in p1213 + p1415)
    hazard = [{"load": CPU + k, "calls": v} for k, v in shared.items() if v > 1]

    return {"extp": dict(extp), "literal": {f"r{r}<-0x{p:X}": n for (r, p), n in lit.items()},
            "pairs_r12r13": len(p1213), "pairs_r14r15": len(p1415),
            "per_helper": regs, "helpers_without_callers": unknown,
            "inherited_page_calls": inherited, "shared_page_loads": hazard}


def main(argv):
    master = os.path.join(ROOT, "..", "definition", "4B0907551G-350241-original.bin")
    hookmap = os.path.join(ROOT, "analysis", "hookmap_4B0907551G.json")
    for i, a in enumerate(argv):
        if a == "--master":
            master = argv[i + 1]
        if a == "--hookmap":
            hookmap = argv[i + 1]
    hm = json.load(open(hookmap))
    r = census(master, hm)

    lines = []
    lines.append("far-path census — %s" % os.path.basename(master))
    lines.append("")
    lines.append("1) EXTP page-register histogram")
    for k in sorted(r["extp"]):
        lines.append("   extp r%-2d : %d" % (k, r["extp"][k]))
    lines.append("")
    lines.append("2) literal calibration page loads")
    for k in sorted(r["literal"]):
        lines.append("   %-10s : %d" % (k, r["literal"][k]))
    lines.append("")
    lines.append("3) pointer pairs with a following CALLS")
    lines.append("   (r12 offset, r13 page) : %d" % r["pairs_r12r13"])
    lines.append("   (r14 offset, r15 page) : %d" % r["pairs_r14r15"])
    lines.append("")
    lines.append("4) per helper: page register(s) needed by the stubs")
    lines.append("   %-10s %-8s %-8s %s" % ("helper", "r13", "r15", "shift"))
    for t, v in sorted(r["per_helper"].items(), key=lambda kv: int(kv[0], 16)):
        lines.append("   %-10s %-8d %-8d %s" % (t, v["callers_r13"], v["callers_r15"],
                                                ",".join(v["regs"])))
    lines.append("")
    lines.append("5) call sites with no page register set nearby (inherited): %d"
                 % len(r["inherited_page_calls"]))
    for x in r["inherited_page_calls"]:
        lines.append("   0x%06X -> helper 0x%06X" % (x["call"], x["helper"]))
    lines.append("")
    lines.append("6) page loads shared by more than one helper call (double-shift risk): %d"
                 % len(r["shared_page_loads"]))
    for x in r["shared_page_loads"]:
        lines.append("   0x%06X shared by %d calls" % (x["load"], x["calls"]))
    if r["helpers_without_callers"]:
        lines.append("")
        lines.append("7) helpers with no recognised caller pair: %s"
                     % ", ".join(r["helpers_without_callers"]))
    txt = "\n".join(lines) + "\n"
    print(txt)
    open(os.path.join(ROOT, "analysis", "far_census.txt"), "w").write(txt)
    json.dump(r["per_helper"], open(os.path.join(ROOT, "analysis", "far_regs.json"), "w"),
              indent=1)
    print("wrote analysis/far_census.txt and analysis/far_regs.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
