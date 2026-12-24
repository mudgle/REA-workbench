#!/usr/bin/env python3
"""Extract function slices from the CK360763 Ghidra disassembly export.
Usage: slicedis.py <disassembly.txt> <outdir> <addr> [<addr> ...]
Addrs are 6-hex-digit CPU addresses (or 0x-prefixed).
Writes one file per function plus a combined file.
"""
import re, sys, os

def main():
    dis, outdir, addrs = sys.argv[1], sys.argv[2], [a.lower().replace('0x','').zfill(6) for a in sys.argv[3:]]
    os.makedirs(outdir, exist_ok=True)
    want = set(addrs)
    funcs = []
    cur = None
    buf = []
    with open(dis, 'r', encoding='utf-8', errors='replace') as f:
        for line in f:
            m = re.match(r'^; ===== function (\S+) @ ([0-9a-f]+) =====', line.rstrip('\n'))
            if m:
                if cur is not None:
                    funcs.append((cur, buf))
                cur = m.group(2)
                buf = [line.rstrip('\n')]
            elif cur is not None:
                buf.append(line.rstrip('\n'))
    if cur is not None:
        funcs.append((cur, buf))
    combined = []
    found = set()
    for addr, lines in funcs:
        if addr in want:
            found.add(addr)
            p = os.path.join(outdir, f'func_{addr}.asm')
            with open(p, 'w', encoding='utf-8') as g:
                g.write('\n'.join(lines) + '\n')
            combined.extend(lines)
            combined.append('')
    p = os.path.join(outdir, 'combined.asm')
    with open(p, 'w', encoding='utf-8') as g:
        g.write('\n'.join(combined) + '\n')
    print('found:', ' '.join(sorted(found)))
    print('missing:', ' '.join(sorted(want - found)))

if __name__ == '__main__':
    main()
