"""Build suite/edc15defs.js from VAGSuite symbol CSVs.

Inputs : catalogue/edc15p_symbols.csv, catalogue/originals_symbols.csv (from
         tools/vs_extract_symbols.ps1)
Output : suite/edc15defs.js  (window.EDC15_DEFS = { sw: {p, m:[[name,addr,len,nx,ny,ya,xa,cb,xu,yu],...]} })
"""
import csv, re, json, os, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSVS = [os.path.join(ROOT, "catalogue", "edc15p_symbols.csv"),
        os.path.join(ROOT, "catalogue", "originals_symbols.csv")]
OUT = os.path.join(ROOT, "suite", "edc15defs.js")

part_re = re.compile(r"(0[0-9A-Z]{2}9060\d{2,3}[A-Z]{0,2})")
sw_re = re.compile(r"_(\d{6})(?:_|[.])")
cb_re = re.compile(r"\s*\[?codeblock\s+\d+(?:,\s*manual)?\]?\s*", re.I)

def main():
    cat = collections.defaultdict(dict)
    quality = {}
    parts = {}
    for path in CSVS:
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8") as f:
            r = csv.reader(f, delimiter="|")
            next(r)
            for row in r:
                if len(row) < 12 or row[4] == "Unknown maps":
                    continue
                m = part_re.search(row[0]); s = sw_re.search(row[0])
                if not m or not s:
                    continue
                part, sw = m.group(1), "1037" + s.group(1)
                parts[sw] = part
                name = re.sub(r"\s+", " ", cb_re.sub(" ", row[3])).strip()
                name = re.sub(r"\s*,?\s*\d+x\d+\]?\s*$", "", name).strip(" ,]")
                name = re.sub(r"\s*\]\s*$", "", name).strip()
                cm = re.search(r"codeblock (\d+)", row[3])
                cb = int(cm.group(1)) if cm else 0
                try:
                    addr, ln, xl, yl, xa, ya = (int(row[i]) for i in (6, 7, 8, 9, 10, 11))
                except ValueError:
                    continue
                if not (0 < addr < 0x80000) or ln <= 0 or ln > 0x2000 or xl < 1 or yl < 1 or xl * yl * 2 != ln:
                    continue
                key = (addr, ln)
                if key not in cat[sw] or (row[4] == "Detected maps" and quality.get((sw, key)) != "Detected maps"):
                    xu = row[15].strip() if len(row) > 15 else ""
                    yu = row[16].strip() if len(row) > 16 else ""
                    cat[sw][key] = [name, addr, ln, xl, yl, ya, xa, cb, xu, yu]
                    quality[(sw, key)] = row[4]
    js = {sw: {"p": parts.get(sw, ""), "m": sorted(cat[sw].values(), key=lambda x: x[1])} for sw in cat}
    body = "window.EDC15_DEFS=" + json.dumps(js, separators=(",", ":"), ensure_ascii=False) + ";\n"
    open(OUT, "w", encoding="utf-8").write(body)
    print("SWs %d, maps %d, bytes %d" % (len(js), sum(len(v["m"]) for v in js.values()), os.path.getsize(OUT)))

if __name__ == "__main__":
    main()
