#!/usr/bin/env python3
"""Look up Ghidra functions.csv by address. Usage: q_funcs.py <addr> [<addr>...]"""
import csv, sys
p = r'C:\REA\deepseek\mappack\CK360763\ghidra\exports\functions.csv'
rows = []
with open(p, newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        rows.append(row)
for a in sys.argv[1:]:
    v = int(a, 16)
    hit = None
    for row in rows:
        lo = int(row['body_min'], 16); hi = int(row['body_max'], 16)
        if lo <= v <= hi:
            hit = row; break
    if hit:
        print(a, hit['entry'], hit['name'], hit['body_min'], hit['body_max'], hit['size_bytes'])
    else:
        print(a, 'NOT FOUND')
