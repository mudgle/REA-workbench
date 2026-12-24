"""Probe LSuite (KESS DEV*.dll host) from Python via pywinauto.

Usage: py tools/lsuite_probe.py <bin> [dll]
Loads the file in LSuite, clicks Run and prints identification/checksum status.
Note: Save in the GUI writes the loaded buffer unchanged in automated runs,
so this is a status probe, not a correction oracle.
"""
import os, sys, time
from pywinauto.application import Application

LS = os.path.join(os.path.dirname(__file__), "lsuite")
EXE = os.path.join(LS, "._cache_LSuite.exe")
INI = os.path.join(LS, "options.ini")


def probe(binfile, dll="DEV013.dll"):
    ini = ("[General]\nLibPath=%s\nAutoSearch=false\nBinFile=%s\nLibFile=%s\nCurrentDir=%s\n"
           % ((LS + "/Dll").replace("\\", "/"), binfile.replace("\\", "/"),
              (LS + "/Dll/" + dll).replace("\\", "/"), os.path.dirname(binfile).replace("\\", "/")))
    open(INI, "w", encoding="ascii").write(ini)
    app = Application(backend="uia").start(EXE, work_dir=LS)
    time.sleep(4.5)
    try:
        dlg = app.window(title="LSuite 1.0")
        dlg.child_window(title="Run", control_type="Button").click_input()
        time.sleep(3)
        texts = [c.window_text() for c in dlg.descendants(control_type="Text")]
        ident = res = None
        for i, t in enumerate(texts):
            if t.strip() == "Identification:" and i + 1 < len(texts):
                ident = texts[i + 1]
            if t.strip() == "Checksums:" and i > 0:
                res = texts[i - 1]
        return ident, res
    finally:
        try:
            app.kill()
        except Exception:
            pass


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    print(probe(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "DEV013.dll"))
