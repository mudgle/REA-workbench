# Per-file X-ray validation against the public preview

Run date: 2027-01-02. Source: `POST https://mapbin.app/api/xray/check` (the
public read-only preview endpoint), one response per unique SHA-256 in the
local 601-file EDC15 dump corpus.

Artifacts:

- `XRAY_PREVIEW_VALIDATION.json` — complete per-image comparison
- `XRAY_PREVIEW_VALIDATION.csv` — same data as a spreadsheet
- `xray_preview_validation_raw.jsonl` — compact cached endpoint responses
  (counts and found-name lists only, no firmware bytes)

## Coverage

| Metric | Result |
|---|---:|
| EDC15 files in the local dump | 601 |
| Unique SHA-256 images queried | 541 |
| `eligible: true` responses | 502 |
| Ineligible / preview unavailable | 39 |

The public preview is intentionally not the same as the full supplied reports.
It often returns counts without the corresponding label list. It also lags our
newer hook signatures, so strict equality is not the right headline metric.

## Results

| Field | Comparable | Agreement | Notes |
|---|---:|---:|---|
| Free-flash bytes | 502 | **502 / 502 (100 %)** | Exact agreement at whole-corpus scale |
| Labels where preview returned a count | 161 | **159 / 161 (98.8 %)** | Both disagreements are HH 363171: ours 31, preview 32 |
| Labels where preview returned zero | 341 | not comparable | Preview emitted `labels: 0` rather than a label list |
| Hooks | 502 | 130 / 502 strict | Preview was never higher than our count |
| Verified free RAM (the reference rows in the dump) | 3 | **3 / 3** | DE 225, old A4 307, group-217 369 |

### Hook differences

| Our hooks | Preview hooks | Images |
|---:|---:|---:|
| 7 | 7 | 130 |
| 7 | 6 | 194 |
| 7 | 5 | 174 |
| 6 | 5 | 4 |

The preview never reported more hooks than our scanner. The paid reports show
the additional classes are real: the old A4 `1037352254` report says seven
hooks while the current preview endpoint says five, and group-217
`1037352930` likewise says seven vs five in the preview. DE `1037363698`
agrees at seven.

Conclusion: the public preview is useful for bulk free-flash and non-zero-label
checks, but it is not a complete independent ground truth for the new hook
classes. It should not cause us to remove hooks that are present in the
supplied reports. The evidence-grade UI therefore does not promote generic
hook rows to "corpus verified" solely from this endpoint.

## Re-run

```bat
python tools\fetch_xray_preview_validation.py --workers 4
node tools\xray_preview_compare.js
```

The fetch script caches by SHA-256 and resumes automatically. The response cache
contains no firmware bytes.
