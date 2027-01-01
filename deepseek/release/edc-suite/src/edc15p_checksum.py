"""EDC15P (Edc15pV41 / Edc15pV41V2) checksum engine - Python port.

Faithful port of the rolling-hash worker of Reference suite's checksum.rs
(refsuite.exe FUN_140250f40), as re-implemented byte-exactly in edcweb/checksum.js
and validated against real refsuite-sealed images.

Layout per family (block "end" = address AFTER the block, checksum stored in the
last 4 bytes of the block):

  Edc15pV41    : 0x14000, 0x4C000, 0x50000, 0x50B80, 0x5C000, 0x60000, 0x60B80,
                 0x6C000, 0x70000, 0x70B80, 0x7C000   (11 = 8 blocks + 3 codeblock
                 checksums at +0xB7A, taken from RefSuite EDC15P_checksum's table)
  Edc15pV41V2  : 0x14000, 0x58000, 0x64000, 0x7C000   (top block skips all-0xC3 pages >= 0x60000)

The layout is DERIVED from the file's own stored checksums whenever they are
consistent, so a file is always re-sealed with the layout it was built with.
"""

START = 0x10000
S6 = 0x8631
S7 = 0xEFCD
PAGE = 0x4000
M32 = 0xFFFFFFFF


def _rotl16(v, s):
    v &= 0xFFFF
    s &= 0xF
    return (((v << s) | (v >> (16 - s))) & 0xFFFF) if s else v


def _rotr16(v, s):
    v &= 0xFFFF
    s &= 0xF
    return (((v >> s) | (v << (16 - s))) & 0xFFFF) if s else v


def region_bytes(buf, end, skips):
    """Logical byte list for a block: [START,end) minus skip ranges."""
    if not skips:
        return buf[START:end]
    parts = []
    p = START
    for s, e in sorted(skips):
        if s > p:
            parts.append(buf[p:s])
        p = max(p, e)
    if p < end:
        parts.append(buf[p:end])
    return b"".join(parts)


def hash_bytes(a):
    """Rolling hash over a contiguous byte string. Returns (low16, high16)."""
    A = 0
    B = 0
    N = len(a)
    p = 0
    guard = N - 8
    while True:
        w0 = a[p] | (a[p + 1] << 8)
        A = (A ^ w0) & M32
        sh = B & 0xF
        if sh:
            uV10 = _rotl16(A, sh)
            A = uV10
            carry = uV10 & 1
        else:
            carry = 0
        w1 = a[p + 2] | (a[p + 3] << 8)
        B = (A ^ ((B - (carry + w1)) & M32)) & M32
        if guard <= p + 4:
            break
        w2 = a[p + 4] | (a[p + 5] << 8)
        w3 = a[p + 6] | (a[p + 7] << 8)
        A = (A - w2 - 0x2554) & M32
        uV10b = (w3 ^ (B & 0xFFFF)) & 0xFFFF
        B = _rotr16(uV10b, A & 0xF)
        p += 8
        if not (p < guard):
            break
    w7 = a[guard] | (a[guard + 1] << 8)
    sh2 = B & 0xF
    uV8 = (w7 ^ A) & 0xFFFF
    if sh2:
        r = _rotl16(uV8, sh2)
        uV8v = r
        uV6 = r & 1
    else:
        uV6 = 0
        uV8v = uV8
    w7b = a[N - 6] | (a[N - 5] << 8)
    low = (uV8v - S6 - 0x2554) & 0xFFFF
    high = (_rotl16(S7, S6 & 0xF) ^ uV8v ^ ((B - (uV6 + w7b)) & 0xFFFF)) & 0xFFFF
    return low & 0xFFFF, high & 0xFFFF


def hash_block(buf, end, skips=None):
    return hash_bytes(region_bytes(buf, end, skips))


def stored(buf, end):
    return buf[end - 4] | (buf[end - 3] << 8), buf[end - 2] | (buf[end - 1] << 8)


def all_c3_page(buf, p):
    return all(x == 0xC3 for x in buf[p:p + PAGE])


def c3_gaps(buf, end):
    """Maximal runs of whole all-0xC3 pages inside [START,end)."""
    runs = []
    p = START
    while p + PAGE <= end:
        if all_c3_page(buf, p):
            s = p
            while p + PAGE <= end and all_c3_page(buf, p):
                p += PAGE
            runs.append((s, p))
        else:
            p += PAGE
    return runs


CANON = [
    dict(family="Edc15pV41",
         ends=[0x14000, 0x4C000, 0x50000, 0x5C000, 0x60000, 0x6C000, 0x70000, 0x7C000],
         specific=[0x4C000, 0x50000, 0x5C000, 0x60000, 0x6C000, 0x70000], v2=False),
    dict(family="Edc15pV41V2",
         ends=[0x14000, 0x58000, 0x64000, 0x7C000],
         specific=[0x58000, 0x64000], v2=True),
]


def _rule_skip(canon, buf, end):
    if not canon["v2"]:
        return []
    if end >= 0x70000:
        return [g for g in c3_gaps(buf, end) if g[0] >= 0x60000]
    return []


def canonical_layout(buf, vmap):
    df, v2 = CANON
    df_spec = [x for x in df["specific"] if x in vmap]
    v2_spec = [x for x in v2["specific"] if x in vmap]
    if df_spec and not v2_spec:
        hit = df
    elif v2_spec and not df_spec:
        hit = v2
    else:
        return None
    for e in vmap:
        if e not in hit["ends"]:
            return None
    blocks = []
    for end in hit["ends"]:
        blocks.append(dict(end=end, skips=vmap[end] if end in vmap else _rule_skip(hit, buf, end)))
    broken = [e for e in hit["ends"] if e not in vmap]
    if not broken:
        return None
    return dict(blocks=blocks, complete=True, source="canonical", family=hit["family"], broken=broken)


def _u16(buf, o):
    return buf[o] | (buf[o + 1] << 8)


def tag_layout(buf):
    """Block layout from the checksum trailer tag (KESS/DEV013 method).

    Every block trailer is: filler, 2-byte tag, 32-bit checksum. The tag word at
    0x13FFA repeats at every block end, so it identifies the block layout even
    when the stored checksums themselves are broken/stale.
    """
    tag = _u16(buf, 0x13FFA)
    if tag in (0xC3C3, 0xFFFF, 0):
        return None
    ends = [e for e in range(0x14000, 0x80001, 0x4000) if _u16(buf, e - 6) == tag]
    if len(ends) < 2 or ends[0] != 0x14000:
        return None
    fam = None
    if 0x58000 in ends or 0x64000 in ends:
        fam = CANON[1]
    elif 0x4C000 in ends or 0x5C000 in ends:
        fam = CANON[0]
    blocks = []
    for e in ends:
        blocks.append(dict(end=e, skips=_rule_skip(fam, buf, e) if fam else []))
    return dict(blocks=blocks, complete=True, source="tag",
                family=(fam["family"] if fam else None))


V41_ENDS = [0x14000, 0x4C000, 0x50000, 0x50B80, 0x5C000, 0x60000, 0x60B80, 0x6C000, 0x70000, 0x70B80, 0x7C000]


def derive_blocks(buf):
    """Derive this file's checksum block layout from its own valid stored checksums."""
    tag0 = _u16(buf, 0x13FFA)
    if tag0 in (0xE094, 0xE441):
        return dict(blocks=[dict(end=e, skips=[]) for e in V41_ENDS], complete=True, source="v41")
    if tag0 == 0xE124:
        blocks = []
        for e in (0x14000, 0x58000, 0x64000, 0x7C000):
            sk = [g for g in c3_gaps(buf, e) if g[0] >= 0x60000] if e == 0x7C000 else []
            blocks.append(dict(end=e, skips=sk))
        if all(hash_block(buf, b["end"], b["skips"]) == stored(buf, b["end"]) for b in blocks):
            for e in (0x58B80, 0x70000):
                sk = [g for g in c3_gaps(buf, e) if g[0] >= 0x60000] if e >= 0x60000 else []
                if hash_block(buf, e, sk) == stored(buf, e):
                    blocks.append(dict(end=e, skips=sk))
            return dict(blocks=blocks, complete=True, source="v2")
    blocks = []
    vmap = {}
    for end in range(0x14000, 0x80001, PAGE):
        st = stored(buf, end)
        if (st[0] == 0xC3C3 and st[1] == 0xC3C3) or (st[0] == 0 and st[1] == 0):
            continue
        gaps = c3_gaps(buf, end)
        cands = [[]]
        for g in gaps:
            cands.append([g])
        if len(gaps) > 1:
            cands.append(list(gaps))
        for c in cands:
            h = hash_block(buf, end, c)
            if h[0] == st[0] and h[1] == st[1]:
                blocks.append(dict(end=end, skips=c))
                vmap[end] = c
                break
    complete = len(blocks) >= 2 and blocks[-1]["end"] >= 0x7C000
    if complete:
        return dict(blocks=blocks, complete=True, source="derived")
    canon = canonical_layout(buf, vmap)
    if canon:
        return canon
    tag = tag_layout(buf)
    if tag:
        return tag
    return dict(blocks=blocks, complete=False, source="derived")


def verify(buf, blocks):
    bad = []
    for b in blocks:
        h = hash_block(buf, b["end"], b["skips"])
        s = stored(buf, b["end"])
        if h != s:
            bad.append(dict(end=b["end"], computed=h, stored=s))
    return bad


def reseal(buf, blocks):
    """Recompute and write all checksums, ascending. Returns #changed."""
    changed = 0
    for b in sorted(blocks, key=lambda x: x["end"]):
        end = b["end"]
        h = hash_block(buf, end, b["skips"])
        old = stored(buf, end)
        buf[end - 4] = h[0] & 0xFF
        buf[end - 3] = (h[0] >> 8) & 0xFF
        buf[end - 2] = h[1] & 0xFF
        buf[end - 1] = (h[1] >> 8) & 0xFF
        if old != h:
            changed += 1
    return changed
