import os, struct
D = r'C:\REA\me71'
o = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
s = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

TBL = 0x01FC00
recs = []
for k in range(40):
    off = TBL + 16*k
    if off + 16 > len(o): break
    x, a, b, y, z, w = struct.unpack_from('<HIIHHH', o, off)
    if not (0x800000 <= a <= 0x8FFFFF and a <= b): break
    recs.append(dict(off=off, x=x, a=a, b=b, y=y, z=z, w=w))

def wsum(buf, a, b, zero=None):
    """32-bit sum of 16-bit LE words over [a,b]; zero (start,end) excluded/substituted"""
    tot = 0
    i = a - 0x800000
    end = b - 0x800000 + 1
    n = end - i
    if n % 2:
        n -= 1
    vals = struct.unpack_from('<%dH' % (n // 2), buf, i)
    tot = sum(vals)
    if zero:
        za, zb = zero
        zi = (za - 0x800000 - i) // 2
        zn = (zb - za + 1) // 2
        tot -= sum(vals[zi:zi+zn])
    return tot

print(f'{"record":>8} {"block":>19} {"stored lo/hi":>14} {"orig sum":>12} {"ok":>3}  {"stage1 sum":>12} {"ok":>3}')
bad_o = bad_s = 0
for r in recs:
    a, b = r['a'], r['b']
    sub = None
    if a - 0x800000 <= r['off'] <= b - 0x800000:
        sub = (r['off'], r['off'] + 7)
    so = wsum(o, a, b, sub)
    ss = wsum(s, a, b, sub)
    ok_o = ((so & 0xFFFF) == r['y'] and ((so >> 16) & 0xFFFF) == r['z'])
    ok_s = ((ss & 0xFFFF) == r['y'] and ((ss >> 16) & 0xFFFF) == r['z'])
    bad_o += (not ok_o); bad_s += (not ok_s)
    print(f'0x{r["off"]:06X} 0x{a:06X}-0x{b:06X}  0x{r["y"]:04X}/0x{r["z"]:04X} '
          f'0x{so:08X} {"OK" if ok_o else "BAD":>3}  0x{ss:08X} {"OK" if ok_s else "BAD":>3}'
          + ('  (contains table)' if sub else ''))
print(f'\norig bad={bad_o}  stage1 bad={bad_s}  of {len(recs)} blocks')
