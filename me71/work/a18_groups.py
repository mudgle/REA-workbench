import os, struct
from collections import Counter
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

runs = []
i = 0
n = len(o)
while i < n:
    if o[i] != s[i]:
        j = i
        while j < n and o[j] != s[j]:
            j += 1
        runs.append((i, j)); i = j
    else:
        i += 1

groups = []
for a, b in runs:
    if groups and a - groups[-1][1] < 0x20:
        groups[-1][1] = b
    else:
        groups.append([a, b])

print(f'{len(runs)} runs -> {len(groups)} groups\n')
for ga, gb in groups:
    offs = [r for r in runs if ga <= r[0] < gb]
    starts = [r[0] for r in offs]
    print('=' * 88)
    print(f'group 0x{ga:06X}-0x{gb:06X}  ({gb-ga} bytes, {len(offs)} runs)')
    if len(starts) >= 3:
        base = min(starts)
        deltas = [x - base for x in starts]
        best = None
        for p in range(4, 0x120):
            c = Counter(d % p for d in deltas)
            cnt = c.most_common(1)[0][1]
            if cnt >= max(3, len(deltas) - 1):
                if best is None or p < best[0]:
                    best = (p, cnt)
        if best:
            print(f'  row stride candidate: {best[0]} bytes (0x{best[0]:X}), consistent changes: {best[1]}/{len(deltas)}')
    # word-level deltas (16-bit LE) by aligned pairs
    seen = set()
    words = []
    for a, b in offs:
        for w in range(a - (a % 2), b, 2):
            if w in seen: continue
            seen.add(w)
            ov = struct.unpack_from('<H', o, w)[0]
            sv = struct.unpack_from('<H', s, w)[0]
            words.append((w, ov, sv))
    print(f'  {len(words)} 16-bit words touched')
    for w, ov, sv in words[:26]:
        d = sv - ov
        pct = (d / ov * 100) if ov else 0
        print(f'    0x{w:06X}  {ov:6d} (0x{ov:04X}) -> {sv:6d} (0x{sv:04X})  {d:+7d}  {pct:+6.1f}%')
