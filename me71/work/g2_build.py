"""Build the completed Stage 1 candidate from the supplied Stage1 file."""
import os, sys, struct, json
sys.path.insert(0, r'C:\REA\me71\work')
from xdflib import parse_xdf, read_cells, read_axis, ev

D = r'C:\REA\me71\definition'
SRC = r'C:\REA\me71\pack\me71\Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'
OUTDIR = r'C:\REA\me71\candidate'
os.makedirs(OUTDIR, exist_ok=True)
OUT = os.path.join(OUTDIR, '4B0907551G-350241-stage1c-raw.bin')

buf = bytearray(open(SRC, 'rb').read())
orig = bytes(buf)
T = {t['title']: t for t in parse_xdf(os.path.join(D, '4B0907551G-350241-tuner.xdf'))}
audit = []

def rd(off, bits):
    return buf[off] if bits == 8 else (buf[off] | (buf[off + 1] << 8))

def wr(off, bits, v):
    v = max(0, min((1 << bits) - 1, int(v)))
    if bits == 8:
        buf[off] = v
    else:
        buf[off] = v & 0xFF
        buf[off + 1] = (v >> 8) & 0xFF

def cell_off(t, r, c):
    return t['addr'] + (r * t['cols'] + c) * (t['bits'] // 8)

def apply(t, r, c, new_raw, why):
    off = cell_off(t, r, c)
    old = rd(off, t['bits'])
    if old == new_raw:
        return
    wr(off, t['bits'], new_raw)
    audit.append(dict(map=t['title'], row=r, col=c, off=off, bits=t['bits'],
                      old_raw=old, new_raw=int(new_raw), why=why))

# 1+2. LDRXN / LDRXNZK -> clamp to 155 %
CAP = round(155.0 / 0.0234375)
for name in ('LDRXN', 'LDRXNZK'):
    t = T[name]
    for c in range(t['cols']):
        v = rd(cell_off(t, 0, c), t['bits'])
        if v > CAP:
            apply(t, 0, c, CAP, 'LDRXN target capped at 155 %')

# 3. KFLDRL -> duty ceiling 97.5 %
CAPD = round(97.5 / 0.005)
t = T['KFLDRL']
for r in range(t['rows']):
    for c in range(t['cols']):
        v = rd(cell_off(t, r, c), t['bits'])
        if v > CAPD:
            apply(t, r, c, CAPD, 'KFLDRL duty ceiling capped at 97.5 %')

# 4. KFMIOP -> +3 % at high load, 4000-7000 rpm
t = T['KFMIOP']
for r in range(10, 16):
    for c in range(8, 11):
        v = rd(cell_off(t, r, c), t['bits'])
        apply(t, r, c, round(v * 1.03), 'KFMIOP +3 % headroom, high load')

# 5. KFMI_UM -> +5 %
t = T['KFMI_UM']
for c in range(t['cols']):
    v = rd(cell_off(t, 0, c), t['bits'])
    apply(t, 0, c, round(v * 1.05), 'KFMI_UM +5 % monitoring allowance')

# 6. KFZW / KFZW2 -> -1.5 deg on the two highest used load columns, 4000-6520 rpm
for name in ('KFZW', 'KFZW2'):
    t = T[name]
    for r in range(10, 16):
        for c in (8, 9):
            v = rd(cell_off(t, r, c), t['bits'])
            apply(t, r, c, (v - 2) & 0xFF, 'ignition -1.5 deg at high load')

# 7. KFLAMKRL -> enrich on ignition retard 1.00 -> 0.95 where retard >= 15 deg
t = T['KFLAMKRL']
for r in (3, 4, 5):
    for c in range(t['cols']):
        v = rd(cell_off(t, r, c), t['bits'])
        apply(t, r, c, 122, 'enrich on ignition retard 1.00 -> 0.95')

# 8. KFDLULS -> +100 hPa (not in the tuner xdf; verified address 0x19793)
KFDLULS = dict(title='KFDLULS', addr=0x19793, rows=8, cols=8, bits=8)
for r in range(8):
    for c in range(8):
        off = KFDLULS['addr'] + r * 8 + c
        v = buf[off]
        apply(KFDLULS, r, c, min(255, v + 20), 'overboost threshold +100 hPa')

open(OUT, 'wb').write(bytes(buf))
print(f'wrote {OUT}  ({len(buf)} bytes, {len(audit)} cells changed)')

# group summary
from collections import Counter
cnt = Counter(a['map'] for a in audit)
for k, v in cnt.items():
    print(f'   {k:<10} {v:3d} cells')
json.dump(audit, open(os.path.join(OUTDIR, 'edit_audit.json'), 'w'), indent=1)
print('audit ->', os.path.join(OUTDIR, 'edit_audit.json'))
