import os, struct, csv
from PIL import Image, ImageDraw, ImageFont

D = r'C:\REA\me71'
O = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
S = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

AREAS = [
    ('A', 0x011A40, 0x011B37, '10 x 12 words, col 10 raised ~+10%'),
    ('B', 0x0132D0, 0x0132E6, 'small block, 5 words +5..10%'),
    ('C', 0x014F80, 0x014FC7, '8-bit block (+1..5 counts)'),
    ('D', 0x01D340, 0x01D47F, '16 x 10 words, limiter 19000 -> ~20000'),
    ('E', 0x01D656, 0x01D6D5, '8 x 8 Q15 table, corner +3%'),
    ('F', 0x01D878, 0x01D897, '16-point curve x1.388'),
    ('G', 0x01D8BA, 0x01D8D9, '16-point curve x1.388 (copy)'),
    ('H', 0x01FC18, 0x01FC51, 'block checksum records'),
    ('I', 0x073C78, 0x073C87, '6 words in 6-byte-record table'),
    ('J', 0x0FFFE0, 0x0FFFE7, 'main checksum pair'),
]

def area_of(off):
    for n, a, b, d in AREAS:
        if a <= off <= b:
            return n, d
    return '?', ''

runs = []
i = 0
while i < len(O):
    if O[i] != S[i]:
        j = i
        while j < len(O) and O[j] != S[j]:
            j += 1
        runs.append((i, j)); i = j
    else:
        i += 1

words = {}
for a, b in runs:
    for w in range(a - (a % 2), b, 2):
        words[w] = None

rows = []
for w in sorted(words):
    ov = struct.unpack_from('<H', O, w)[0]
    sv = struct.unpack_from('<H', S, w)[0]
    n, desc = area_of(w)
    rows.append([f'0x{w:06X}', n, ov, f'0x{ov:04X}', sv, f'0x{sv:04X}',
                 sv - ov, f'{(sv-ov)/ov*100:+.2f}' if ov else '', desc])

csv_path = os.path.join(D, 'stage1_word_changes.csv')
with open(csv_path, 'w', newline='', encoding='utf-8') as f:
    wr = csv.writer(f)
    wr.writerow(['file_offset', 'area', 'old_u16', 'old_hex', 'new_u16', 'new_hex', 'delta', 'delta_pct', 'area_note'])
    wr.writerows(rows)
print('wrote', csv_path, len(rows), 'words')

# ---------------- chart ----------------
W, H = 1500, 1000
img = Image.new('RGB', (W, H), 'white')
dr = ImageDraw.Draw(img)
try:
    f_big = ImageFont.truetype('seguetui.ttf', 22)
    f_mid = ImageFont.truetype('seguetui.ttf', 17)
    f_sm = ImageFont.truetype('seguetui.ttf', 14)
except Exception:
    f_big = f_mid = f_sm = ImageFont.load_default()

def series(off, n):
    return [struct.unpack_from('<H', O, off + 2*k)[0] for k in range(n)], \
           [struct.unpack_from('<H', S, off + 2*k)[0] for k in range(n)]

def panel(x0, y0, w, h, title, o_vals, s_vals, sub=''):
    dr.rectangle([x0, y0, x0 + w, y0 + h], outline='#bbbbbb')
    allv = o_vals + s_vals
    lo, hi = min(allv), max(allv)
    pad = (hi - lo) * 0.12 or 1
    lo -= pad; hi += pad
    def px(k, v):
        return x0 + 40 + (w - 60) * (k / max(1, len(o_vals) - 1)), y0 + h - 30 - (h - 60) * (v - lo) / (hi - lo)
    for frac in (0, .25, .5, .75, 1):
        yy = y0 + h - 30 - (h - 60) * frac
        dr.line([x0 + 40, yy, x0 + w - 20, yy], fill='#eeeeee')
        dv = lo + (hi - lo) * frac
        dr.text((x0 + 4, yy - 7), f'{dv:,.0f}', fill='#666666', font=f_sm)
    for vals, col in ((o_vals, '#1f6fb2'), (s_vals, '#d9534f')):
        pts = [px(k, v) for k, v in enumerate(vals)]
        dr.line(pts, fill=col, width=3)
        for p in pts:
            dr.ellipse([p[0]-3, p[1]-3, p[0]+3, p[1]+3], fill=col)
    dr.text((x0 + 40, y0 + 8), title, fill='#222222', font=f_mid)
    if sub:
        dr.text((x0 + 40, y0 + 30), sub, fill='#666666', font=f_sm)

dr.text((40, 20), 'ME7.1 Audi A6 2.7T 4B0907551G - Stage1 vs Original', fill='#111111', font=f_big)
dr.text((40, 50), 'blue = original   red = Stage1   (raw 16-bit values, little-endian)', fill='#555555', font=f_sm)

oA, sA = series(0x011A40, 120)
panel(40, 80, 700, 260, 'A  0x011A40: 10x12 table, column 10 (every 12th word)', oA, sA,
      'values 8,850-10,414  +8.1% / +10.2%')
oD, sD = series(0x01D340, 160)
panel(760, 80, 700, 260, 'D  0x01D340: 16x10 table (limiter cells 19000)', oD, sD,
      '19,000 -> 19,376 / 19,766 / 19,964   (+2.0 .. +5.1%)')
oF, sF = series(0x01D878, 16)
panel(40, 370, 700, 260, 'F  0x01D878: 16-point curve', oF, sF, 'x1.388 (+38.8%)')
oG, sG = series(0x01D8BA, 16)
panel(760, 370, 700, 260, 'G  0x01D8BA: 16-point curve (second copy)', oG, sG, 'x1.388 (+38.8%)')
oE, sE = series(0x01D656, 64)
panel(40, 660, 700, 260, 'E  0x01D656: 8x8 table, Q15 (0x8000 = 1.0)', oE, sE, 'top-left +3%, rest -2/-3 counts')
oC, sC = series(0x014F80, 40)
panel(760, 660, 700, 260, 'C  0x014F80: 8-bit block (byte pairs)', oC, sC, '126..134 -> up to 130..134')

png = os.path.join(D, 'stage1_curves.png')
img.save(png)
print('wrote', png)
