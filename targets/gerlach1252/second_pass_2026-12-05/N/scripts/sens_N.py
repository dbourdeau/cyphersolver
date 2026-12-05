"""sens_N.py <N folder> (sens_M.py with N's calls): for the sensitivity lines, list each read word of the frozen count that rests on
a given image call (IMAGE_CHECK_N.tsv row whose sign lies in the word's first-pass span), on key_v3.1 R5 (an FE read r in the
word's pass-2 signs; words_N.tsv column R5_signs) or on a manual read-as (manual_N.json). Spans recomputed by words_N.py."""
import re, sys, collections, json
W = sys.argv[1]
src = open(f"{W}/scripts/words_N.py", encoding="utf-8").read().split('with open(f"{W}/words_N.tsv"')[0]
g = {"__name__": "x"}; sys.argv = ["x", W]; exec(src, g)
B1, IC, out = g["B1"], g["IC"], g["out"]
M = json.load(open(f"{W}/manual_N.json", encoding="utf-8"))
body = open(f"{W}/reading_N_pass2_body.md", encoding="utf-8").read()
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
    if new == "4U" and old in ("4R", "4L"): c.append("u (4U for 4R/4L)")
    if new == "SIG SEVEN": c.append("de (SIG SEVEN for ARW)")
    if new == "OAR" and old != "OAR": c.append("k (OAR for ARW/OL)")
    if new == "FL2" and old != "FL2": c.append("f (FL2 for FE/EUR)")
    if new == "SEVENX" and old == "SEVEN": c.append("p (SEVENX for SEVEN)")
    if len(new.split()) == 2 and new != "SIG SEVEN": c.append("inserted sign (reader left one out)")
    if new == "": c.append("removed sign")
    if new == "SEVEN" and old == "ARW": c.append("e (SEVEN for ARW after G)")
    if (new, old) in (("H", "HB"), ("HB", "H"), ("HASH", "H"), ("4L", "H")): c.append("n/s/m/l (H, HB, HASH, 4L)")
    if new in ("4L",) and old == "4U": c.append("l (4L for 4U)")
    if new in ("TRI", "ST", "CC", "OL", "SIG", "EUR") and old != new: c.append("other label change")
    if new == old and "confirmed" in cls and r[2].endswith("?") and old == "FE": c.append("FE confirmed (EUR body)")
    return c
res = collections.defaultdict(list); occ = collections.Counter()
for r, ok in zip(out, status):
    occ[(r[0], r[1], r[2])] += 1
    if not ok: continue
    cats = set()
    for t in r[10]:
        if t in rowat: cats |= set(cat(rowat[t]))
    if int(r[8]) > 0: cats.add("R5 (FE read r)")
    if f"{r[0]}|{r[1]}|{r[2]}|{occ[(r[0], r[1], r[2])]}" in M["read_as"]: cats.add("read-as (manual)")
    for c in cats: res[c].append(f"{r[0]}.{r[1]} {r[6]}")
read = sum(status)
for c in sorted(res): print(f"{c}\t{len(res[c])}\t{read} - {len(res[c])} = {read - len(res[c])}\t" + "; ".join(res[c]))
def union(*cs): return len(set().union(*[set(res[c]) for c in cs]))
for combo in [("u (4U for 4R/4L)", "R5 (FE read r)"), ("de (SIG SEVEN for ARW)", "k (OAR for ARW/OL)"), ("read-as (manual)", "moderate")]:
    n = union(*combo); print("UNION", " + ".join(combo), n, f"{read} - {n} = {read - n}")
