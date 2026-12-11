"""Décode les passages (transcription/passages.tsv, jetons 'tok=val1601') avec la clé 1598 gelée. usage: decode_1598.py KEY ALIAS passages.tsv"""
import sys, csv, re
kf, af, pf = sys.argv[1:4]
alias = {r[0]: r[1] for r in csv.reader(open(af), delimiter="\t") if r and not r[0].startswith("#")}
key = {}; src = {}
for r in csv.reader(open(kf), delimiter="\t"):
    if r and not r[0].startswith("#"): key[r[0]] = r[1] + ("/" + r[2] if r[2] else ""); src[r[0]] = r[4]
def lab(t):
    t = t.strip().rstrip("?"); t = alias.get(t, t); b = t.replace("'", "")
    for c in (t, b, b.replace("_", "^"), b.replace("^", "_"), b.replace("^", "").replace("_", "")):
        if c in key: return c
for line in open(pf):
    if line.startswith("#") or not line.strip(): continue
    c = line.rstrip("\n").split("\t")
    toks = [m.group(1) for m in re.finditer(r"(\S+?)=(.*?)(?=\s\S+?=|$)", c[4])]
    out = []
    for t in toks:
        l = lab(t)
        if l is None: out.append(f"‹{t}›")
        else: out.append(key[l] + ("°" if src[l] == "repli1601" else ""))
    print(c[0], c[1], c[2], "|", " ".join(toks)); print("   ->", ".".join(out))
