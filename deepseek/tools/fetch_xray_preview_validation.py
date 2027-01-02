#!/usr/bin/env python3
"""Fetch the public preview counts for the EDC15 corpus, one response per unique image.

The endpoint is read-only and returns counts only. Responses are cached by SHA-256
in JSONL so an interrupted run can resume without repeating completed requests.
The cache is local-only; the final comparison records contain no firmware bytes.
"""
import argparse
import concurrent.futures
import hashlib
import json
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

ENDPOINT = "https://mapbin.app/api/xray/check"
EDC15_RE = re.compile(r"0389060|0459060|0289060|0749060")
LOCK = threading.Lock()


def select_files(root):
    out = []
    for p in sorted(root.iterdir(), key=lambda x: x.name):
        if not p.is_file() or p.stat().st_size != 0x80000:
            continue
        if not EDC15_RE.search(p.name) and p.name != "SVRL test.bin":
            continue
        out.append(p)
    return out


def post_file(path, timeout, retries=5):
    data = path.read_bytes()
    boundary = "----EDC15XrayPreviewValidation"
    body = (("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"%s\"\r\n"
             "Content-Type: application/octet-stream\r\n\r\n" % (boundary, path.name)).encode() +
            data + ("\r\n--%s--\r\n" % boundary).encode())
    req = urllib.request.Request(ENDPOINT, data=body,
                                 headers={"Content-Type": "multipart/form-data; boundary=" + boundary,
                                          "User-Agent": "Mozilla/5.0 (EDC15P local validation)"})
    last = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(min(120, 5 * (2 ** attempt)))
                continue
            raise
        except Exception as e:
            last = e
            time.sleep(min(60, 3 * (2 ** attempt)))
    raise last


def compact(path, sha, j):
    pv = j.get("preview") or {}
    return {
        "sha256": sha,
        "files": [path.name],
        "eligible": j.get("eligible"),
        "family": j.get("family"),
        "variant": j.get("variant"),
        "software": j.get("software"),
        "counts": j.get("counts"),
        "previewHooksFound": [h.get("name") for h in pv.get("hooks", []) if h.get("found")],
        "previewSignalsFound": [s.get("name") for s in pv.get("signals", []) if s.get("found")],
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump", default=str(Path(__file__).resolve().parents[1] / "dump"))
    ap.add_argument("--out", default=str(Path(__file__).resolve().parents[1] / "docs" / "xray_preview_validation_raw.jsonl"))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=180)
    args = ap.parse_args()
    files = select_files(Path(args.dump))
    groups = {}
    for p in files:
        sha = hashlib.sha256(p.read_bytes()).hexdigest()
        groups.setdefault(sha, []).append(p)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    done = {}
    if out.exists():
        for line in out.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    rec = json.loads(line)
                    done[rec["sha256"]] = rec
                except Exception:
                    pass
    todo = [sha for sha in groups if sha not in done]
    print("selected=%d unique=%d cached=%d todo=%d workers=%d" %
          (len(files), len(groups), len(done), len(todo), args.workers), flush=True)
    if not todo:
        return
    fh = out.open("a", encoding="utf-8")
    failures = []

    def one(sha):
        path = groups[sha][0]
        started = time.time()
        try:
            j = post_file(path, args.timeout)
            rec = compact(path, sha, j)
            rec["files"] = sorted(p.name for p in groups[sha])
            rec["elapsed"] = round(time.time() - started, 2)
            with LOCK:
                fh.write(json.dumps(rec, ensure_ascii=True) + "\n")
                fh.flush()
            return True, sha, rec.get("software"), (rec.get("counts") or {}).get("hooks"), time.time() - started
        except Exception as e:
            failures.append((sha, path.name, repr(e)))
            print("ERROR", path.name, repr(e), flush=True)
            return False, sha, None, None, time.time() - started

    try:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = [ex.submit(one, sha) for sha in todo]
            done_count = 0
            for f in concurrent.futures.as_completed(futs):
                done_count += 1
                ok, sha, sw, hooks, elapsed = f.result()
                if done_count % 10 == 0 or done_count == len(todo):
                    print("progress %d/%d last_ok=%s sw=%s hooks=%s elapsed=%.1fs failures=%d" %
                          (done_count, len(todo), ok, sw, hooks, elapsed, len(failures)), flush=True)
    finally:
        fh.close()
    print("DONE unified=%d cached=%d failures=%d" %
          (len({r[0] for r in []}), len(todo) - len(failures), len(failures)))
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
