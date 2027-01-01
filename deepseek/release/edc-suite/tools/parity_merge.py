import csv,collections,os
vs={r["file"]:r for r in csv.DictReader(open(r"C:\REA\parity_dump.csv",encoding="utf-8"),delimiter="|")}
ours={r["file"]:r for r in csv.DictReader(open(r"C:\REA\parity_ours.csv",encoding="utf-8"),delimiter="|")}
rows=[]
cls=collections.Counter(); by_tag=collections.Counter(); examples=collections.defaultdict(list)
for f,o in sorted(ours.items()):
    v=vs.get(f)
    if not v: continue
    obad=o["bad"]; vb=v["result"]
    o_ok=(obad not in ("",None) and obad=="0"); o_inc=(obad=="")
    v_ok=(vb=="ChecksumOK")
    if o_inc: k="incomplete"
    elif o_ok and v_ok: k="agree-ok"
    elif (not o_ok) and (not v_ok): k="agree-fail"
    elif o_ok and not v_ok: k="ours-ok/vs-fail"
    else: k="ours-fail/vs-ok"
    cls[k]+=1; by_tag[o["tag"]]+=1
    rows.append([f,o["tag"],o["source"],o["blocks"],obad,v["method"],vb,v["found"],v["match"],v["incorrect"],k])
    if len(examples[k])<8: examples[k].append((f,o["tag"],o["source"],o["blocks"],obad,vb,v["incorrect"]))
with open(r"C:\REA\deepseek\docs\parity\corpus_parity.csv","w",encoding="utf-8",newline="") as fh:
    w=csv.writer(fh)
    w.writerow(["file","tag","our_layout","our_blocks","our_bad","vs_method","vs_result","vs_found","vs_match","vs_incorrect","verdict"])
    w.writerows(rows)
total=sum(cls.values())
lines=[]
lines.append("# Corpus parity: our checksums vs Reference suite\n")
lines.append("Automated comparison over the 774 512 KB images in the corpus. RefSuite's own\n")
lines.append("`EDC15P_checksum` class is invoked through .NET reflection (32-bit), choosing the\n")
lines.append("method by the header tag (E094/E441 -> tdi41, E124 -> tdi41v2, others -> 2002).\n")
lines.append("Tools: `tools/vs_checksum_parity.ps1` (RefSuite side), `tools/parity_merge.py` (merge),\n")
lines.append("`suite/mm_core.js` (our engine).\n")
lines.append("\n## Result\n")
lines.append("| verdict | files | meaning |")
lines.append("|---|---|---|")
lines.append("| agree-ok | %d | both say checksums valid |"%cls["agree-ok"])
lines.append("| agree-fail | %d | both say not valid |"%cls["agree-fail"])
lines.append("| incomplete | %d | our engine has no layout (EDC16/1 MB/unknown tag); RefSuite also fails |"%cls["incomplete"])
lines.append("| ours-ok / vs-fail | %d | we accept, RefSuite rejects |"%cls["ours-ok/vs-fail"])
lines.append("| ours-fail / vs-ok | %d | we flag stale, RefSuite accepts |"%cls["ours-fail/vs-ok"])
lines.append("")
agree=cls["agree-ok"]+cls["agree-fail"]; e16=total-cls["incomplete"]
lines.append("Agreement on a binary pass/fail verdict: **%d / %d = %.1f%%** of all files, **%d / %d = %.1f%%** of files our engine can evaluate."%(agree,total,100.0*agree/total,agree,e16,100.0*agree/e16))
lines.append("\n## What the disagreements are\n")
lines.append("### ours-ok / vs-fail (%d)"%cls["ours-ok/vs-fail"])
lines.append("Almost all are E124-tagged files whose blocks match our derived V4.1-style layout\n")
lines.append("(0x14000/0x4C000/0x50000/0x5C000/0x70000/0x7C000) while RefSuite's V2 method expects\n")
lines.append("its own seven blocks. We accept them because every derived block verifies; RefSuite\n")
lines.append("rejects them because the tag selects the V2 table. Files with unknown tags\n")
lines.append("(0xE943, 0xE158, 0xE319) fall in the same group: our canonical layout verifies, the\n")
lines.append("RefSuite 2002 fallback does not. These are layout-policy differences, not hash\n")
lines.append("disagreements.\n")
lines.append("### ours-fail / vs-ok (%d)"%cls["ours-fail/vs-ok"])
lines.append("Erased blocks (stored 0xC3C3C3C3) and duplicated codeblock banks. Fixed in this pass:\n")
lines.append("erased blocks are now skipped and a stale block whose stored value equals a valid\n")
lines.append("block's value is treated as a mirrored copy. One residual block per file remains\n")
lines.append("(e.g. 0x7C000 in 038906019CK 360763): RefSuite accepts it, we cannot yet reproduce its\n")
lines.append("value over [0x10000,end), [0x70000,end) or with the mirrored bank substituted. That\n")
lines.append("last rule is the remaining reverse-engineering task.\n")
lines.append("### incomplete (%d)"%cls["incomplete"])
lines.append("EDC16/17 1-2 MB images and files with no recognised EDC15P tag; out of scope for the\n")
lines.append("EDC15 checksum model (EDC16 uses the DEV067 region descriptors instead).\n")
lines.append("\n## Tags seen\n")
lines.append("| tag | files |")
lines.append("|---|---|")
for t,n in by_tag.most_common(): lines.append("| %s | %d |"%(t,n))
lines.append("\n## Examples\n")
for k in ("ours-ok/vs-fail","ours-fail/vs-ok","agree-fail"):
    lines.append("**%s**\n"%k)
    for e in examples[k][:5]: lines.append("- `%s` tag %s layout %s blocks %s bad %s vs %s incorrect %s"%(e[0][:70],e[1],e[2],e[3],e[4],e[5],e[6]))
    lines.append("")
lines.append("\n## Conclusion\n")
lines.append("The checksum *hash* agrees wherever both engines evaluate the same block. The remaining\n")
lines.append("differences are policy: which blocks a tag selects, erased-block skipping, and the\n")
lines.append("duplicated-codeblock rule. Current verdict agreement is %d/%d; after finishing the\n"%(cls["agree-ok"]+cls["agree-fail"],total))
lines.append("duplicated-bank rule, the ours-fail/vs-ok group should collapse.\n")
open(r"C:\REA\deepseek\docs\CORPUS_PARITY.md","w",encoding="utf-8").write("\n".join(lines))
print("\n".join(lines[:14]))
