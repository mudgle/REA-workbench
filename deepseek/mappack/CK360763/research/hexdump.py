#!/usr/bin/env python3
"""Hex-dump selected file offsets of the CK image (read-only). Usage: hexdump.py <bin> <off_hex> <len_hex> [base]"""
import sys
p, off, ln = sys.argv[1], int(sys.argv[2], 16), int(sys.argv[3], 16)
base = int(sys.argv[4], 16) if len(sys.argv) > 4 else 0
with open(p, 'rb') as f:
    f.seek(off)
    d = f.read(ln)
for i in range(0, len(d), 16):
    chunk = d[i:i+16]
    hx = ' '.join(f'{b:02X}' for b in chunk)
    asc = ''.join(chr(b) if 32 <= b < 127 else '.' for b in chunk)
    print(f'{off+i:06X}  {hx:<47}  {asc}')
