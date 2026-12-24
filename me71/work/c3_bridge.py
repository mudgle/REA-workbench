"""Bridge: read each 8D0907551G map out of the 8D0907551L binary (they differ by small shifts),
then content-match it into the A6 image with uniqueness + physical-range validation."""
import os, sys, json
import numpy as np
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

BASE = r'C:\REA\me71'
G = parse_xdf(os.path.join(BASE, 'pack2', '8D0907551G-0002-tuner.xdf'))
bL = open(os.path.join(BASE, 'pack', 'me71', '8D0907551L.bin'), 'rb').read()
bA = open(os.path.join(BASE, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
LIMIT = 0x088000

def read_cells_at(buf, addr, rows, cols, bits):
    out = []
    sz = bits // 8
    if sz == 1:
        for r in range(rows):
            o = addr + r * cols
            out.append(list(buf[o:o + cols]))
    else:
        for r in range(rows):
            o = addr + r * cols * 2
            out.append([buf[o + 2 * c] | (buf[o + 2 * c + 1] << 8) for c in range(cols)])
    return out

def phys_ok(t, m):
    lo = float(t['zmin']) if t['zmin'] else None
    hi = float(t['zmax']) if t['zmax'] else None
    vals = [ev(t['zmath'], v) for row in m for v in row]
    vals = [v for v in vals if v is not None]
    if not vals:
        return False, None
    if lo is None or hi is None or hi <= lo:
        return True, (min(vals), max(vals))
    span = hi - lo
    inside = sum(1 for v in vals if lo - 0.1 * span <= v <= hi + 0.1 * span) / len(vals)
    return inside > 0.95, (min(vals), max(vals))

def smooth(m):
    d = [abs(b - a) for row in m for a, b in zip(row, row[1:])]
    flat = [v for row in m for v in row]
    rng = (max(flat) - min(flat)) or 1
    return (sum(d) / len(d)) / rng if d else 0

def source_cells(t):
    """read the map out of the L binary near the G address, pick the best local alignment"""
    best = None
    for d in range(-0x100, 0x101, 2):
        a = t['addr'] + d
        if a < 0:
            continue
        try:
            m = read_cells_at(bL, a, t['rows'], t['cols'], t['bits'])
        except Exception:
            continue
        ok, rng = phys_ok(t, m)
        if not ok:
            continue
        s = smooth(m)
        if best is None or s < best[0]:
            best = (s, d, m)
    return best

def find_in_A(v, bits, t):
    n = len(v)
    if bits == 8:
        s = np.frombuffer(bA[:LIMIT], dtype=np.uint8).astype(np.float64)
    else:
        s = np.frombuffer(bA[:LIMIT - (LIMIT % 2)], dtype='<u2').astype(np.float64)
    vv = np.array(v, dtype=np.float64)
    cs = np.concatenate(([0.0], np.cumsum(s * s)))
    cross = np.correlate(s, vv, 'valid')
    ss = cs[n:] - cs[:-n]
    score = np.maximum(ss - 2 * cross + float(np.dot(vv, vv)), 0)
    i = int(np.argmin(score))
    rng = float(vv.max() - vv.min()) or 1.0
    rel = float(np.sqrt(score[i] / n)) / rng
    # uniqueness
    lo = max(0, i - 0x800); hi = min(len(score), i + 0x801)
    masked = score.copy(); masked[lo:hi] = np.inf
    second = float(np.min(masked)) if np.isfinite(np.min(masked)) else np.inf
    ratio = second / max(score[i], 1e-9)
    return i, rel, ratio

found = []
for t in G:
    n = t['rows'] * t['cols']
    if n < 6:
        continue
    src = source_cells(t)
    if src is None:
        continue
    s, d, m = src
    v = [x for row in m for x in row]
    if len(set(v)) < 4:
        continue
    pos, rel, ratio = find_in_A(v, t['bits'], t)
    if rel > 0.08 or ratio < 4:
        continue
    m4 = read_cells_at(bA, pos, t['rows'], t['cols'], t['bits'])
    ok, rng = phys_ok(t, m4)
    if not ok:
        continue
    found.append(dict(title=t['title'], g=t['addr'], l=t['addr'] + d, a6=pos, rel=round(rel, 4),
                      ratio=round(ratio, 1), rows=t['rows'], cols=t['cols'], bits=t['bits'],
                      math=t['zmath'], unit=t['zunit'], pmin=rng[0], pmax=rng[1], desc=t['desc'][:60]))

found.sort(key=lambda r: r['rel'])
print(f'new/fortified matches: {len(found)}')
for r in found:
    print(f'{r["rel"]:6.3f} x{r["ratio"]:<6} {r["title"]:<13} G:0x{r["g"]:05X} A6:0x{r["a6"]:05X} '
          f'{r["rows"]}x{r["cols"]} {r["bits"]}b {r["math"]} {r["unit"]:<9} {r["pmin"]:.1f}..{r["pmax"]:.1f}')
json.dump(found, open(os.path.join(BASE, 'work', 'g_bridge.json'), 'w'), indent=1)
