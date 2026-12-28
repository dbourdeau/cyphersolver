"""Rebuild decryption/ from the key and test the key. python3 decode.py [--check]

decryption/*.txt is the unedited output: for each group the entry, with the fifth digit or the form sign. The test compares rows
with the key of 1925 (../dioikitikon1925/key) and with the 1937 printing of the dictionary, as key/entries.tsv says."""
import random, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; O = H.parent / "dioikitikon1925/key"
rd = lambda p: [l.split("\t") for l in p.read_text(encoding="utf-8").splitlines() if l and l[0] != "#"][1:]
IDX = {r[1]: int(r[0]) for r in rd(O / "row_order.tsv")}; E25 = {r[0] for r in rd(O / "entries.tsv")}
KEY = {r[0]: r for r in rd(H / "key/entries.tsv")}; FORM = {r[0]: r[2] for r in rd(H / "key/forms.tsv")}
DIG = {"1": "nom. sg.", "3": "gen. sg.", "5": "acc. sg.", "8": "gen. pl.", "9": "9"}; CLEAR = {"1922", "3378", "26962"}
bad = 0
for f in sorted((H / "transcriptions").glob("E*.txt")):
    def sub(m):
        g = m[0]
        if g in CLEAR: return g
        b, t = (g, "") if g in KEY or g in FORM else (g[:4], g[4:])
        w = KEY[b][2] if b in KEY else "= " + FORM[b] if b in FORM else "[" + g + "]"
        return "{" + w + (" (" + DIG[t] + ")" if t else "") + "}"
    body = "\n".join(l for l in f.read_text(encoding="utf-8").splitlines() if l[0] != "#")
    out = "# " + f.stem + ": unedited output of the key (decode.py). {dictionary entry (case digit)}; the rest is in clear.\n" + re.sub(r"\b\d{3,5}\b", sub, body) + "\n"
    p = H / "decryption" / f.name
    if "--check" in sys.argv: bad += p.read_text(encoding="utf-8") != out
    else: p.write_text(out, encoding="utf-8", newline="\n")
P = []
for b, r in KEY.items():
    if r[3] == "row25": assert r[4] in E25, b; want = IDX[r[4][2:]]
    elif r[3] == "book": pg, row, off = r[4].split("/"); want = (IDX[row] + int(off)) % 100
    else: continue
    P.append((b, r[2], r[3], IDX[b[2:]], want))
dist = lambda a, b: min((a - b) % 100, (b - a) % 100)
for b, e, t, a, w in P: print(b, e, t, "steps off:", dist(a, w))
for t in ("row25", "book"):
    q = [(a, w) for _, _, k, a, w in P if k == t]
    print(t, "exact", sum(a == w for a, w in q), "within 1", sum(dist(a, w) < 2 for a, w in q), "within 2", sum(dist(a, w) < 3 for a, w in q), "of", len(q))
ob = [p[3] for p in P]; wa = [p[4] for p in P]; random.seed(1922); best = 0; tot = 0
for _ in range(100000):
    random.shuffle(wa); n = sum(a == w for a, w in zip(ob, wa)); best = max(best, n); tot += n
print("exact rows, all:", sum(p[3] == p[4] for p in P), "of", len(P), "| shuffled 100000 times: mean %.2f, best %d" % (tot / 1e5, best))
print("groups fixed by the clear text only:", sum(r[3] == "text" for r in KEY.values()), "of", len(KEY)); print("files that differ:", bad); sys.exit(bool(bad))
