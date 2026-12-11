"""Usage: dec.py vocab.json OFFSET fichier.txt  -> chaque mot : mot=décodage(n-OFFSET) ; '?' si absent du vocabulaire."""
import json, sys, re, bisect
v = {int(k): w for k, w in json.load(open(sys.argv[1])).items()}
import os
pp=next((q for q in (os.path.join(os.path.dirname(sys.argv[1]) or '.', n) for n in ('slater1890_patch.json', 'vocab_patch.json')) if os.path.exists(q)), '')
if os.path.exists(pp): v.update({int(k): w for k, w in json.load(open(pp)).items()})
off = int(sys.argv[2]); txt = open(sys.argv[3]).read()
r = {}
for n, w in v.items(): r.setdefault(w, n)
keys = sorted(v); words = [v[k] for k in keys]
def num(w):
    if w in r: return r[w], ''
    # interpolation : position alphabétique entre voisins (pour mots manquants à l'OCR)
    s = sorted(r.items(), key=lambda x: x[0])
    al = [x[0] for x in s]; i = bisect.bisect_left(al, w)
    if 0 < i < len(al):
        a, b = s[i-1][1], s[i][1]
        if 0 < b - a <= 3: return a + 1, '~'
    return None, ''
out = []
for line in txt.splitlines():
    toks = re.findall(r"[A-Za-z][A-Za-z\-']*|\S", line)
    row = []
    for t in toks:
        if not t[0].isalpha(): row.append(t); continue
        n, m = num(t.lower())
        if n is None:
            al=sorted(r); i=bisect.bisect_left(al,t.lower())
            lo=r[al[i-1]] if i>0 else 0; hi=r[al[i]] if i<len(al) else 25000
            row.append(f"{t}=?({v.get((lo-off)%25000)}..{v.get((hi-off)%25000)})"); continue
        p = (n - off) % 25000
        if p in v: row.append(f"{t}={v[p]}{m}")
        else:
            a=max([k for k in keys if k<p] or [0]); b=min([k for k in keys if k>p] or [0])
            row.append(f"{t}=[{v.get(a)}<{p-a}|{b-p}>{v.get(b)}]{m}")
    out.append(' '.join(row))
print('\n'.join(out))
