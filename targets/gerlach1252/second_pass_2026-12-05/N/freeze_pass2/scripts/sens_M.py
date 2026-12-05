"""sens_M.py <M folder> (sens_H.py with M names and M's calls; R4 does not apply to M): for the sensitivity lines, list each read word of the frozen count that rests on a given image call
(IMAGE_CHECK_H.tsv row whose sign lies in the word's span) or on R4 (an MM in the span). Spans recomputed as words_H.py does."""
import re, sys, collections, runpy
W = sys.argv[1]
src = open(f"{W}/scripts/words_M.py", encoding="utf-8").read()
src = src.replace('out.append([page, f"{ln:02d}", w, kind, dec, target, p2, st, note[:140]])', 'out.append([page, f"{ln:02d}", w, kind, dec, target, p2, st, note[:140], [(pg, L, ti) for pg, L, ti, c in span]])')
src = src.split('with open(f"{W}/words_M.tsv"')[0]
g = {"__name__": "x"}; sys.argv = ["x", W]; exec(src, g)
B1, IC, out = g["B1"], g["IC"], g["out"]
body = open(f"{W}/reading_M_pass2_body.md", encoding="utf-8").read()
status = []
for m in re.finditer(r"^`(\d+)\.(\d+)` (.*?)\s*$", body, re.M):
    for w in m.group(3).split(): status.append(not (w.startswith("<") or w.endswith("?") or w == "[?]"))
assert len(status) == len(out)
rowat = {}
for r in IC:
    toks = B1[(r[0], r[1])]; k = [i for i, t in enumerate(toks) if t == r[2]][int(r[3]) - 1]; rowat[(r[0], r[1], k)] = r
def cat(r):
    old, new, cls = r[2].rstrip("?"), r[4], r[5]
    c = []
    if "moderate" in cls: c.append("moderate")
    if new == "4U" and old == "4R": c.append("u (4U for 4R)")
    if new == "SEVENX" and old == "SEVEN": c.append("p (SEVENX for SEVEN)")
    if new == "OAR" and old != "OAR": c.append("k (OAR)")
    if new == "OL" and old != "OL": c.append("l (OL for ARW)")
    if new == "DOT" and old == "THE": c.append("i (DOT for THE)")
    if new == "S3": c.append("s (S3 for #)")
    if new == "STAR" and old == "X": c.append("m (STAR for X)")
    if new in ("DQ", "TRI") and old != new: c.append("d/t (DQ, TRI)")
    return c
res = collections.defaultdict(list)
for r, ok in zip(out, status):
    if not ok: continue
    cats = set()
    for t in r[9]:
        if t in rowat: cats |= set(cat(rowat[t]))
    for c in cats: res[c].append(f"{r[0]}.{r[1]} {r[6]}")
for c in sorted(res): print(c, len(res[c]), "; ".join(res[c]))
