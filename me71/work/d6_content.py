"""Port the A6 2.7T T-box definition onto the user's 4B0907551G binary by content matching."""
import os, sys, json
import numpy as np
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, ev

BASE = r'C:\REA\me71'
T = parse_xdf(os.path.join(BASE, 'pack3', '4B0907551T-0001-20261203', '4B0907551T-0001-tuner.xdf'))
tb = open(os.path.join(BASE, 'stock', '4B0907551T.bin'), 'rb').read()
A = open(os.path.join(BASE, 'pack', 'me71',
    'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
LIMIT = 0x088000

def cells(buf, t, addr=None):
    a = t['addr'] if addr is None else addr
    m = read_cells(buf, a, t['rows'], t['cols'], t['bits'])
    return np.array([v for row in m for v in row], dtype=np.float64)

def phys_ok(t, v):
    ph = [ev(t['zmath'], x) for x in v]
    ph = [p for p in ph if p is not None]
    if not ph:
        return False
    lo = float(t['zmin']) if t['zmin'] else None
    hi = float(t['zmax']) if t['zmax'] else None
    if lo is None or hi is None or hi <= lo:
        return True
    span = hi - lo
    return sum(1 for p in ph if lo - 0.1 * span <= p <= hi + 0.1 * span) / len(ph) > 0.95

def search(v, bits):
    n = len(v)
    if bits == 8:
        s = np.frombuffer(A[:LIMIT], dtype=np.uint8).astype(np.float64)
        blk = bytes(np.array(v, dtype=np.uint8))
    else:
        s = np.frombuffer(A[:LIMIT - (LIMIT % 2)], dtype='<u2').astype(np.float64)
        blk = np.array(v, dtype='<u2').tobytes()
    p0 = A.find(blk)
    exact = p0 >= 0 and A.find(blk, p0 + 1) < 0
    cs = np.concatenate(([0.0], np.cumsum(s * s)))
    cross = np.correlate(s, v, 'valid')
    ss = cs[n:] - cs[:-n]
    score = np.maximum(ss - 2 * cross + float(np.dot(v, v)), 0)
    i = int(np.argmin(score))
    rng = float(v.max() - v.min()) or 1.0
    rel = float(np.sqrt(score[i] / n)) / rng
    masked = score.copy()
    masked[max(0, i - 0x400): i + 0x401] = np.inf
    second = float(np.min(masked)) / max(float(score[i]), 1e-9)
    return i, rel, second, exact

rows = []
for t in T:
    if t['rows'] * t['cols'] < 6:
        continue
    try:
        v = cells(tb, t)
    except Exception:
        continue
    if len(set(v.tolist())) < 4:
        continue
    i, rel, ratio, exact = search(v, t['bits'])
    va = cells(A, t, i) if i + len(v) <= LIMIT else None
    ok_phys = phys_ok(t, va) if va is not None else False
    conf = 'exact' if exact else ('high' if (rel < 0.05 and ratio > 5 and ok_phys) else
                                  ('medium' if (rel < 0.12 and ratio > 3 and ok_phys) else None))
    rows.append(dict(title=t['title'], t_addr=t['addr'], a6=i, rel=round(rel, 4), ratio=round(ratio, 1),
                     exact=exact, phys=ok_phys, conf=conf, rows=t['rows'], cols=t['cols'], bits=t['bits'],
                     math=t['zmath'], unit=t['zunit'], desc=t['desc'][:60]))

good = [r for r in rows if r['conf']]
print(f'accepted {len(good)} of {len(rows)} tables')
for r in sorted(good, key=lambda x: (x['conf'], x['rel'])):
    print(f"  {r['conf']:<6} {r['title']:<13} T:0x{r['t_addr']:05X} -> A6:0x{r['a6']:05X} (d=0x{r['t_addr']-r['a6']:04X}) "
          f"{r['rows']}x{r['cols']} {r['bits']}b rel={r['rel']:.3f} ratio={r['ratio']:.0f}")
json.dump(rows, open(os.path.join(BASE, 'work', 't_port.json'), 'w'), indent=1)
