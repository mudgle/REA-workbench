import hashlib, os, sys, struct

D = r'C:\REA\me71'
files = {
 'orig': 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original',
 'stage1': 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1',
 'car': 'me7.1-autosta luettu.bin',
 'ecu': 'me7.1-irtoecusta luettu.bin',
}
data = {}
for k, v in files.items():
    with open(os.path.join(D, v), 'rb') as f:
        data[k] = f.read()
    print(k, len(data[k]), hashlib.md5(data[k]).hexdigest(), hashlib.sha1(data[k]).hexdigest()[:12])

o = data['orig']; s = data['stage1']
# halves
print('\nhalf compare orig:', o[:524288] == o[524288:])
print('half compare stage1:', s[:524288] == s[524288:])

def diffranges(a, b):
    out = []
    i = 0; n = len(a)
    while i < n:
        if a[i] != b[i]:
            j = i
            while j < n and a[j] != b[j]:
                j += 1
            out.append((i, j))
            i = j
        else:
            i += 1
    return out

for name in ['stage1', 'car', 'ecu']:
    r = diffranges(o, data[name])
    tot = sum(b - a for a, b in r)
    print(f'\n{name}: {len(r)} differing runs, {tot} bytes differ vs orig')
    for a, b in r[:80]:
        print(f'  0x{a:06X}-0x{b:06X} ({b-a} bytes)')

# compare car vs ecu
r = diffranges(data['car'], data['ecu'])
print(f'\ncar vs ecu: {len(r)} runs, {sum(b-a for a,b in r)} bytes')
for a, b in r[:40]:
    print(f'  0x{a:06X}-0x{b:06X} ({b-a})')
