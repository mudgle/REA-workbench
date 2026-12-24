#!/usr/bin/env python3
"""Extract an address range from a Ghidra disassembly export.
Usage: slicerange.py <disassembly.txt> <lo_hex> <hi_hex> [outfile]
"""
import sys, re
dis, lo, hi = sys.argv[1], int(sys.argv[2], 16), int(sys.argv[3], 16)
out = sys.argv[4] if len(sys.argv) > 4 else None
lines = []
with open(dis, 'r', encoding='utf-8', errors='replace') as f:
    for line in f:
        m = re.match(r'^([0-9A-Fa-f]{6})\s', line)
        if m:
            a = int(m.group(1), 16)
            if lo <= a < hi:
                lines.append(line.rstrip('\n'))
        elif line.startswith('; ===== function'):
            # keep function headers preceding the range
            pass
txt = '\n'.join(lines)
if out:
    with open(out, 'w', encoding='utf-8') as g:
        g.write(txt + '\n')
    print(f'{len(lines)} lines -> {out}')
else:
    print(txt)
