#!/usr/bin/env python3
"""Query references.csv. Usage: q_refs.py [--from lo-hi] [--to lo-hi] [--type T] [--code]"""
import csv, sys, argparse
ap = argparse.ArgumentParser()
ap.add_argument('--refs', default=r'C:\REA\deepseek\mappack\CK360763\ghidra\exports\references.csv')
ap.add_argument('--from', dest='frm')
ap.add_argument('--to', dest='to')
ap.add_argument('--type')
ap.add_argument('--contains')
a = ap.parse_args()
def rng(s):
    lo, hi = s.split('-')
    return int(lo, 16), int(hi, 16)
fr = rng(a.frm) if a.frm else None
to = rng(a.to) if a.to else None
with open(a.refs, newline='', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        try:
            fa = int(row['from'], 16); ta = int(row['to'], 16)
        except Exception:
            continue
        if fr and not (fr[0] <= fa <= fr[1]): continue
        if to and not (to[0] <= ta <= to[1]): continue
        if a.type and row['type'] != a.type: continue
        if a.contains and a.contains not in row['instruction']: continue
        print(f"{row['from']} -> {row['to']} {row['type']} {row['instruction']}")
