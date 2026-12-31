"""Counts letter 9 by RULE.md: python3 count_l09.py (reads words_l09.tsv and ../../key.py, writes count_l09.txt).
Each of the 158 cipher groups is read by the key, read by the clear copy, or a hole. For each hole of 20 December 2026 the word of the
copy is put back into cipher with the key and compared with the group as written: signs that the folder already treats as look-alikes
(c/e, o/a/u, r/x, t/z, x/z, u/v, and the homophones r/v, x/z) cost nothing; every other sign changed, missing or extra costs 1; an unread
sign costs 1. "x?" is one sign x read with doubt."""
import csv, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent.parent))
import key
ENC = {p: c[0] for p, c in key.PLAIN_TO_CIPHER.items()}
FREE = {frozenset(p) for p in ("ce", "oa", "ou", "au", "rx", "tz", "xz", "uv", "rv")}
def dist(a, b):
    d = [[i + j if not i * j else 0 for j in range(len(b) + 1)] for i in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            s = 0 if a[i-1] == b[j-1] or frozenset((a[i-1], b[j-1])) in FREE else 1
            d[i][j] = min(d[i-1][j-1] + s, d[i-1][j] + 1, d[i][j-1] + 1)
    return d[-1][-1]
# holes kept open whatever the distance, with the reason (RULE.md, points 2-4)
OPEN = {"zox": "the key gives another word, mau", "gut": "the copy has other wording (q)", "urfe": "the copy has other wording (os da)",
        "ntu[..]?ie": "second half not read on the scan", "u[..]o": "group not read; the name in the copy is doubtful (Oria?)"}
rows = list(csv.DictReader(open(H / "words_l09.tsv", encoding="utf-8"), delimiter="\t"))
out, n = [], dict(key=0, copy=0, hole=0)
for r in rows:
    if not r["hole_20dec"]: n["key"] += 1; continue
    w = r["group_as_written"]
    if w in OPEN: n["hole"] += 1; out.append(f"{r['no']}\t{w}\thole\t{OPEN[w]}"); continue
    want = "".join(ENC[c] for c in r["copy_spelt_out"])
    d = dist(re.sub(r"(?<=[a-zA-Z])\?", "", w).replace("[?]", "?"), want)
    ok = "(?)" not in r["clear_copy"] and d <= 2 and 2 * d <= len(want)
    n["copy" if ok else "hole"] += 1
    out.append(f"{r['no']}\t{w}\t{'read by the copy' if ok else 'hole'}\t{r['clear_copy']} = {want}, distance {d}")
N = len(rows); got = n["key"] + n["copy"]
bar = -(-95 * N // 100)
out += [f"letter 9: {N} cipher groups; key alone {n['key']} ({n['key']/N:.3f}); clear copy {n['copy']}; holes {n['hole']}; key or copy {got} ({got/N:.3f}); bar {bar}"]
(H / "count_l09.txt").write_text("\n".join(out) + "\n", encoding="utf-8"); print("\n".join(out))
