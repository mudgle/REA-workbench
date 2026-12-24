#!/usr/bin/env python3
"""Inline the suite sources into one self-contained index.html."""
import os, sys, re, subprocess, tempfile, shutil
import commentstrip as CS
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = ["mm_core.js", "locator.js", "stage1.js", "dtc_generic.js", "defs.js", "tuning.js", "data.js"]

def main():
    src = open(os.path.join(HERE, "app.html"), encoding="utf-8").read()
    for name in SOURCES:
        tag = '<script src="%s"></script>' % name
        if tag not in src:
            sys.exit("app.html: missing %s" % tag)
        code = CS.strip_js(open(os.path.join(HERE, name), encoding="utf-8").read())
        if "</script>" in code:
            sys.exit("%s must not contain a closing script tag" % name)
        src = src.replace(tag, "<script>\n" + code + "\n</script>")
    import time
    stamp = "build " + time.strftime("%Y-%m-%d %H:%M")
    src = src.replace("__BUILD__", stamp)
    src = CS.strip_html(src)
    out = os.path.join(HERE, "index.html")
    open(out, "w", encoding="utf-8").write(src)
    _syntax_check(out)
    print("wrote %s (%.2f MB)" % (out, len(src) / 1048576.0))

def _syntax_check(html_path):
    """Fail the build if an inline script does not parse (catches missing braces)."""
    html = open(html_path, encoding="utf-8").read()
    scripts = re.findall(r"<script(?![^>]*src=)[^>]*>(.*?)</script>", html, re.S)
    node = shutil.which("node") or os.environ.get("NODE_BIN")
    if not node:
        return
    tmp = tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8")
    tmp.write("\n;\n".join(scripts)); tmp.close()
    try:
        r = subprocess.run([node, "--check", tmp.name], capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit("inline script syntax error:\n" + (r.stderr or "")[:2000])
    finally:
        os.unlink(tmp.name)


if __name__ == "__main__":
    main()
