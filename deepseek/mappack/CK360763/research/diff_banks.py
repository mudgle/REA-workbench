import struct
img=open(r'C:\REA\deepseek\mappack\CK360763\sources\ck360763.bin','rb').read()
# Compare codeblock regions 0x50000-0x5BFFF and 0x70000-0x7BFFF (0xC000)
a=img[0x50000:0x5C000]; b=img[0x70000:0x7C000]
diffs=[i for i in range(len(a)) if a[i]!=b[i]]
print('cb3 vs cb2 body diff count', len(diffs))
# group into ranges
ranges=[]
if diffs:
    s=diffs[0]; p=diffs[0]
    for i in diffs[1:]:
        if i==p+1: p=i
        else:
            ranges.append((s,p)); s=i; p=i
    ranges.append((s,p))
for s,e in ranges:
    print('  file 0x%05X..0x%05X (len %d)  cb3=%s cb2=%s' % (0x50000+s,0x50000+e,e-s+1,a[s:e+1].hex(),b[s:e+1].hex()))
print('total diff bytes', len(diffs))
# Compare tails 0x4C000 (of bank?) vs 0x6C000? etc
for x,y in [(0x4C000,0x6C000),(0x5C000,0x7C000),(0x4C000,0x5C000),(0x6C000,0x7C000)]:
    aa=img[x:x+0x4000]; bb=img[y:y+0x4000]
    df=sum(1 for i in range(0x4000) if aa[i]!=bb[i])
    print('tail diff 0x%X vs 0x%X: %d bytes differ' % (x,y,df))
# Check header first 0x100 bytes of each bank
for base in (0x50000,0x60000,0x70000):
    print('bank 0x%X first 0x60: %s' % (base, img[base:base+0x60].hex(' ')))
# 0x60000 region all C3?
seg=img[0x60000:0x6C000]
print('0x60000-0x6C000 unique bytes:', sorted(set(seg))[:10], 'len',len(seg))
print('0x4C000-0x50000 unique:', sorted(set(img[0x4C000:0x50000]))[:10])
print('0x6C000-0x70000 unique:', sorted(set(img[0x6C000:0x70000]))[:10])
