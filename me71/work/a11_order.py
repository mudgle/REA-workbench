import os, struct
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()

def monotonic_runs(order, minlen=8, maxv=20000):
    out = []
    n = len(o) - 2
    i = 0
    while i < n - 2*minlen:
        vals = []
        j = i
        while j < n:
            v = struct.unpack_from(order, o, j)[0]
            if v > maxv:
                break
            if vals and v <= vals[-1]:
                break
            vals.append(v)
            j += 2
        if len(vals) >= minlen:
            out.append((i, vals))
            i = j
        else:
            i += 2
    return out

for order, name in (('<H', 'LE'), ('>H', 'BE')):
    runs = monotonic_runs(order)
    print(f'{name}: {len(runs)} strictly-increasing runs of >=8 words (each <=20000)')
    for off, vals in runs[:15]:
        print(f'  0x{off:06X} len={len(vals)} {vals[:14]}')
    print()

# look for classic rpm axis starting near 0 with steps
for order, name in (('<H', 'LE'), ('>H', 'BE')):
    hits = []
    for i in range(0, len(o) - 40, 2):
        v = struct.unpack_from(order, o, i)[0]
        if v == 0:
            vals = [struct.unpack_from(order, o, i + 2*k)[0] for k in range(12)]
            if all(b > a for a, b in zip(vals, vals[1:])) and vals[-1] < 9000:
                hits.append((i, vals))
    print(f'{name}: zero-start monotonic 12-word sequences: {len(hits)}')
    for off, vals in hits[:10]:
        print(f'  0x{off:06X} {vals}')
