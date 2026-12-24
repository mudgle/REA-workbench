import os, struct
from PIL import Image, ImageDraw, ImageFont

D = r'C:\REA\me71'
O = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_97D7.Original'), 'rb').read()
S = open(os.path.join(D, 'Audi_A6_2.7TL_2004_Turbo-Benzin___169.2KWKW_Bosch_0261206380_4B0907551G__350241_D8BF.Stage1'), 'rb').read()

W, H = 1500, 1010
img = Image.new('RGB', (W, H), 'white')
dr = ImageDraw.Draw(img)
def font(sz, bold=False):
    for name in (('segoeuib.ttf' if bold else 'segoeui.ttf'), ('arialbd.ttf' if bold else 'arial.ttf')):
        try:
            return ImageFont.truetype(name, sz)
        except Exception:
            pass
    return ImageFont.load_default()
f_big, f_mid, f_sm = font(23, True), font(17, True), font(13)

def w16(b, off, k):
    return struct.unpack_from('<H', b, off + 2*k)[0]

def panel(x0, y0, w, h, title, sub, o_vals, s_vals, xlab=''):
    dr.rectangle([x0, y0, x0 + w, y0 + h], outline='#c8c8c8')
    allv = list(o_vals) + list(s_vals)
    lo, hi = min(allv), max(allv)
    rng = (hi - lo) or 1
    lo -= rng * 0.15; hi += rng * 0.15
    def px(k, v):
        n = max(1, len(o_vals) - 1)
        return (x0 + 62 + (w - 78) * (k / n),
                y0 + 44 + (h - 70) - (h - 74) * (v - lo) / (hi - lo))
    for frac in (0, .25, .5, .75, 1):
        yy = y0 + 44 + (h - 70) - (h - 74) * frac
        dr.line([x0 + 62, yy, x0 + w - 14, yy], fill='#efefef')
        dr.text((x0 + 4, yy - 7), f'{lo + (hi-lo)*frac:,.0f}', fill='#777777', font=f_sm)
    for vals, col in ((o_vals, '#2b6cb0'), (s_vals, '#c53030')):
        pts = [px(k, v) for k, v in enumerate(vals)]
        if len(pts) > 1:
            dr.line(pts, fill=col, width=3)
        for p in pts:
            dr.ellipse([p[0]-3.2, p[1]-3.2, p[0]+3.2, p[1]+3.2], fill=col)
    dr.text((x0 + 62, y0 + 8), title, fill='#111111', font=f_mid)
    dr.text((x0 + 62, y0 + 28), sub, fill='#666666', font=f_sm)
    if xlab:
        dr.text((x0 + 62, y0 + h - 20), xlab, fill='#888888', font=f_sm)

dr.text((40, 18), 'ME7.1  Audi A6 2.7T (4B0907551G, SW 1037350241)  -  Stage1 vs Original', fill='#111111', font=f_big)
dr.text((40, 48), 'blue = original     red = Stage1     values are raw 16-bit little-endian words  (0x01D656 = Q15, 0x8000 = 1.000)', fill='#555555', font=f_sm)

# A: the 10 modified words (col 10 of each 12-word row)
oA = [w16(O, 0x011A54 + 0x18*k, 0) for k in range(10)]
sA = [w16(S, 0x011A54 + 0x18*k, 0) for k in range(10)]
panel(40, 76, 700, 250, 'A   0x011A54  -  one column of a 10x12 block', '+8.1% .. +10.2%   (9,378 -> 10,338 etc.)', oA, sA, '10 rows')

# D: one row of the 16x10 limiter block
oD = [w16(O, 0x01D368, k) for k in range(10)]
sD = [w16(S, 0x01D368, k) for k in range(10)]
panel(760, 76, 700, 250, 'D   0x01D368  -  one row of a 16x10 block', '19,000 cells -> 19,376/19,570/19,964 ; ramp +0.6%..+5.1%  (col 3 is a zero separator)', oD, sD, '10 columns')

# F/G: 16-point curves
oF = [w16(O, 0x01D878, k) for k in range(16)]
sF = [w16(S, 0x01D878, k) for k in range(16)]
panel(40, 350, 700, 250, 'F   0x01D878  -  16-point curve', 'x1.388  (+38.8%)  - the largest change in the file', oF, sF, '16 points')
oG = [w16(O, 0x01D8BA, k) for k in range(16)]
sG = [w16(S, 0x01D8BA, k) for k in range(16)]
panel(760, 350, 700, 250, 'G   0x01D8BA  -  identical second copy', 'x1.388  (+38.8%)  - edited slightly differently in 3 cells', oG, sG, '16 points')

# E: 8 words of one row of the 8x8 Q15 block
oE = [w16(O, 0x01D656, k) for k in range(8)]
sE = [w16(S, 0x01D656, k) for k in range(8)]
panel(40, 624, 700, 250, 'E   0x01D656  -  one row of an 8x8 Q15 block', 'first cell 1.000 -> 1.030 ; others -2/-3 counts', oE, sE, '8 columns (all 8 rows carry the same values)')

# C: 8-bit block
oC = list(O[0x014F80:0x014F80 + 40])
sC = list(S[0x014F80:0x014F80 + 40])
panel(760, 624, 700, 250, 'C   0x014F80  -  8-bit block (bytes, not words)', '126..133 -> up to 130..133  (+1 .. +5 counts)', oC, sC, '40 bytes')

dr.text((40, 900), 'All other differences: B 0x0132D0 (5 words +5..10%), H 0x01FC18 (block checksum records), '
                   'I 0x073C78 (6 words), J 0x0FFFE0 (main checksum pair).', fill='#444444', font=f_sm)
dr.text((40, 924), 'Total 358 bytes changed out of 1,048,576 (0.034%); no code, ID strings or calibration axes touched outside the blocks above.',
        fill='#444444', font=f_sm)

png = os.path.join(D, 'stage1_curves.png')
img.save(png)
print('wrote', png)
