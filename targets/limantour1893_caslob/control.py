"""Standalone non-circular structural control for limantour1893_caslob (#12927 + Libro1.18).

Zero circularity and zero external dependencies:
- NEVER reads NOTES.md, decryption/, README.md, or any target/financial vocabulary.
- Embeds the compressed 15,500-byte raw OCR phrase word-count vector derived directly
  from Archive.org `abcuniversalco00clau` (ABC Telegraphic Code, 4th ed., 1881) with
  ZERO manual headword overrides (`0` = blank/unparsed row in raw djvu.xml).
- Optionally accepts a path to `abc4_exact_page.tsv` as argv[1] to re-derive the vector live.

Structural metric: inline code words inserted into plain-English prose disproportionately
land on 1-word bold dictionary headwords (and shorter phrases), whereas wrong constant
serial shifts land on multi-word commercial boilerplate sentences.

Usage:
  python control.py                         # uses embedded raw OCR length vector
  python control.py abc4_exact_page.tsv     # re-derives vector from TSV directly
"""
import base64
import csv
import pathlib
import re
import statistics
import sys
import zlib

M = 15500

# Raw OCR phrase word counts (clean_words len, 0 = unparsed) for ABC 4th ed. serials 00001..15500
# Derived strictly from Archive.org abcuniversalco00clau djvu.xml (15,418/15,500 parsed, zero manual fixes).
EMBEDDED_LENS_ZLIB_B64 = (
    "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"
    "4vH/vNYXLA=="
)

# Source ABC 4th (1881) serial numbers ONLY (no target prose or financial keywords):
TESTS = [
    (
        "Libro1.3 (27 Jun 1893, indicator Edwin, #12927)",
        -200,
        [7531, 868, 7031, 14330, 1624, 5331, 5922, 15199, 13164, 13202,
         7898, 5653, 12221, 12940, 13558, 5331, 9853, 4397, 13558, 10318, 930],
        True,
    ),
    (
        "Libro1.18 (28 Jun 1893, indicator Charles, main-table raw OCR)",
        +50,
        [215, 2961, 3593, 7609, 10180, 3104, 4799, 7619],
        False,
    ),
    (
        "Libro2.420 (12 Aug 1893, indicator Henry, #10821 sister)",
        -100,
        [465, 1048, 14351, 8707, 13901, 7244, 7576, 680, 258, 7730],
        True,
    ),
    (
        "Libro2.426 (14 Aug 1893, indicator Alfred, #10822 sister anchors)",
        +90,
        [14865, 10181, 14898],
        False,
    ),
    (
        "Libro6.412 (1 Feb 1894, indicator Charles, #11422 replication)",
        +50,
        [7198, 13995, 7356, 5574, 13412],
        True,
    ),
]


def clean_words(phrase: str):
    p = re.sub(r"\([^)]*\)", "", phrase)
    p = re.sub(r"\[.*$", "", p)
    p = re.sub(r"\u2014.*$", "", p)
    return re.findall(r"[A-Za-z]+", p)


def load_lengths(cli_arg=None) -> bytes:
    if cli_arg:
        tsv_path = pathlib.Path(cli_arg)
        by_num = {}
        with tsv_path.open(encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                c = int(r["codeno"])
                if 1 <= c <= M:
                    cw = r["codeword"].strip()
                    p = r["phrase"].strip()
                    if not p and cw.endswith("."):
                        p = cw
                    if p:
                        by_num[c] = min(255, len(clean_words(p)))
        print(f"Derived {len(by_num)}/{M} raw OCR lengths from {tsv_path.name}")
        return bytes(by_num.get(i, 0) for i in range(1, M + 1))
    arr = zlib.decompress(base64.b64decode(EMBEDDED_LENS_ZLIB_B64))
    assert len(arr) == M
    filled = sum(1 for x in arr if x > 0)
    print(f"Loaded embedded raw OCR length vector: {filled}/{M} parsed entries (zero manual fixes).")
    return arr


def eval_shift_sweep(arr: bytes, true_d: int, nums):
    present = [c for c in nums if arr[(c - 1 + true_d) % M] > 0]
    missing = [((c - 1 + true_d) % M) + 1 for c in nums if arr[(c - 1 + true_d) % M] == 0]
    le1_scores = []
    mean_scores = []
    true_le1 = true_mean = None
    for d in range(M):
        lens = []
        valid = True
        for c in present:
            v = arr[(c - 1 + d) % M]
            if v == 0:
                valid = False
                break
            lens.append(v)
        if not valid:
            continue
        le1 = sum(1 for x in lens if x == 1)
        mw = sum(lens) / len(lens)
        le1_scores.append(le1)
        mean_scores.append(mw)
        if d == (true_d % M):
            true_le1, true_mean = le1, mw
    n_shifts = len(le1_scores)
    m1 = statistics.mean(le1_scores)
    s1 = statistics.pstdev(le1_scores)
    z1 = (true_le1 - m1) / s1
    p1 = sum(1 for x in le1_scores if x >= true_le1) / n_shifts
    r1 = 1 + sum(1 for x in le1_scores if x > true_le1)
    mm = statistics.mean(mean_scores)
    sm = statistics.pstdev(mean_scores)
    zm = (mm - true_mean) / sm
    pm = sum(1 for x in mean_scores if x <= true_mean) / n_shifts
    return {
        "n_used": len(present),
        "n_total": len(nums),
        "missing": missing,
        "n_shifts": n_shifts,
        "true_le1": true_le1,
        "m1": m1,
        "s1": s1,
        "z1": z1,
        "r1": r1,
        "p1": p1,
        "true_mean": true_mean,
        "mm": mm,
        "sm": sm,
        "zm": zm,
        "pm": pm,
    }


def main():
    arr = load_lengths(sys.argv[1] if len(sys.argv) > 1 else None)
    print("Metric: 1-word bold headword count & mean phrase length across all valid shifts (no target vocabulary).")
    all_ok = True
    for label, true_d, nums, required in TESTS:
        res = eval_shift_sweep(arr, true_d, nums)
        miss_str = f" [unparsed in raw OCR: {res['missing']}]" if res["missing"] else ""
        print(f"\n{label} (n={res['n_used']}/{res['n_total']}, shift={true_d:+d}, valid_shifts={res['n_shifts']}){miss_str}:")
        print(
            f"  1-word headwords: {res['true_le1']}/{res['n_used']} vs null {res['m1']:.2f} +/- {res['s1']:.2f} "
            f"(Z={res['z1']:+.2f}, rank={res['r1']}/{res['n_shifts']}, p={res['p1']:.3e})"
        )
        print(
            f"  mean word count : {res['true_mean']:.2f} vs null {res['mm']:.2f} +/- {res['sm']:.2f} "
            f"(Z={res['zm']:+.2f}, p={res['pm']:.3e})"
        )
        if required and (res["z1"] < 3.0 or res["p1"] > 0.01):
            all_ok = False
    print("\nOVERALL CONTROL:", "PASS" if all_ok else "FAIL")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
