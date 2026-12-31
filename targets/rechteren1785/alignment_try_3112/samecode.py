import re, sys, itertools
from collections import Counter
from pathlib import Path
D = Path(sys.argv[1])
def cls(m):
    if not m: return ""
    return {".": "D", "_": "B"}[m[0]] if False else m
def r1039():
    out = []
    for l in (D / "R1039_groups.tsv").open(encoding="utf-8"):
        raw = l.rstrip("\n").split("\t")[0]
        for part in split(raw):
            dg = re.sub(r"[^0-9]", "", re.sub(r"\^(\.\.|\.|_)", "", part)); mk = re.findall(r"\^(\.\.|\.|_)", part)
            k = "" if not mk else ("W" if len(mk) > 1 else "w") + ("dot" if mk[0][0] == "." else "bar")
            out.append((dg, k))
    return out
SPL = {"5^_ 1^_ 9 :? 8 2 2": ["5^_ 1^_ 9", "8 2 2"], "6 2^_ 3^_ 1 2^.. 6": ["6 2^_ 3^_", "1 2^.. 6"], "1 7^. 5^. 1 4 2": ["1 7^. 5^.", "1 4 2"],
       "7^_ 3^_ 3 4^.. 5": ["7^_ 3^_", "3 4^.. 5"], "7^_ . 2^_ 1^_ 1^_": ["7^_", "2^_ 1^_ 1^_"]}
split = lambda raw: SPL.get(raw, [raw])
def sib(rec):
    t = (D / f"{rec}_marked_groups.txt").read_text(encoding="utf-8").split("\n\n", 1)[1]
    return [(a, b) for a, b in re.findall(r"(\d+)([:^+~=\"]?)", t)]
def r2032():
    t = (D / "R2032_known_pair.txt").read_text(encoding="utf-8").split("transcription)\n")[1].split("Mark classes")[0]
    return [(a, b) for a, b in re.findall(r"(\d+)(?:\^(\x27\x27|\x27|__|_))?", t)]
def r1040():
    t = (D / "R1040_transcription.txt").read_text(encoding="utf-8"); t = t.split("#IMAGE NAME: 5453.png")[1].split("#IMAGE NAME: 5459.png")[0]
    out = []
    for l in t.splitlines():
        if l.startswith(("<", "#")): continue
        for g in l.split(","):
            mk = re.findall(r"\^(\x27\x27|\x27|__|_)", g); dg = re.sub(r"\D", "", g)
            if dg and len(dg) < 4: out.append((dg, mk[0] if mk else ""))
    return out
docs = {"R1039": r1039(), "R2051": sib("R2051"), "R2052": sib("R2052"), "R2032": r2032(), "R1040a": r1040()}
for k, v in docs.items(): print(k, len(v), Counter(m for _, m in v))
for x, y in itertools.combinations(docs, 2):
    a, b = Counter(docs[x]), Counter(docs[y])
    A = sorted({m for _, m in a}); B = sorted({m for _, m in b})
    ca = Counter(g for g, _ in docs[x])
    tab = {(p, q): sum(1 for (g, m) in a if m == p and (g, q) in b) for p in A for q in B}
    na = Counter(m for _, m in a); nb = Counter(m for _, m in b)
    print(x, y); 
    for p in A: print("   ", repr(p), " ".join(f"{q!r}:{tab[p,q]}(exp {na[p]*nb[q]/999:.1f})" for q in B))

