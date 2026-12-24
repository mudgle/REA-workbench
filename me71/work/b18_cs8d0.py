import os, struct

D = r'C:\REA\me71\pack\me71'
files = {'8D0907551L.bin': 'stock?', '551L Bosch.bin': 'variant?'}

def find_table(b):
    cands = []
    for off in range(0, len(b) - 16, 2):
        x, s, e = struct.unpack_from('<HII', b, off)
        if 0x800000 <= s <= 0x8FFFFF and s < e <= 0x900000 and 0x2000 <= e - s <= 0x8000:
            cands.append(off)
    return cands

for name in files:
    b = open(os.path.join(D, name), 'rb').read()
    c = find_table(b)
    # cluster
    groups = []
    for off in c:
        if groups and off - groups[-1][-1] <= 16:
            groups[-1].append(off)
        else:
            groups.append([off])
    groups = [g for g in groups if len(g) >= 8]
    print(f'\n{name}: {len(groups)} candidate table cluster(s)')
    for g in groups[:3]:
        base = g[0]
        print(f'   cluster @0x{base:05X} len {len(g)} records')
        bad = 0
        for k, off in enumerate(g):
            x, s, e, lo, hi, nlo = struct.unpack_from('<HIIHHH', b, off)
            n = (e - s + 1) // 2
            tot = sum(struct.unpack_from('<%dH' % n, b, s - 0x800000))
            ok = ((tot & 0xFFFF) == lo) and (((tot >> 16) & 0xFFFF) == hi) and (nlo == ((~lo) & 0xFFFF))
            bad += (not ok)
            if off == base:
                print(f'     first record 0x{off:05X}: 0x{s:06X}-0x{e:06X} stored 0x{hi:04X}{lo:04X} calc 0x{tot:08X} {"OK" if ok else "BAD"}')
        print(f'     mismatches: {bad}/{len(g)}')
    # main checksum pair at 0xFFFE0
    v, iv = struct.unpack_from('<II', b, 0xFFFE0)
    print(f'   main pair @0xFFFE0: v=0x{v:08X} ~v=0x{iv:08X} complement-ok={iv == (~v) & 0xFFFFFFFF}')
