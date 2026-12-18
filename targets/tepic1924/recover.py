"""Retrospective reconstruction from line 5 only. Python 3.9+, standard library."""
from collections import defaultdict
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import gzip
import json
import string
import sys

here = Path(__file__).resolve().parent
lex = Path(sys.argv[1]) if len(sys.argv)>1 else here.parents[1] / "lang/lexicons/es.json.gz"
print("Spanish lexicon", sha256(lex.read_bytes()).hexdigest())
ct = (here / "transcription.txt").read_text(encoding="utf-8")
words = ct.splitlines()[4].split()
alpha = string.ascii_lowercase

def pattern(w):
    return tuple(w.index(ch) for ch in w)

def extend(mapping, cipher, plain):
    d = mapping.copy()
    for c,p in zip(cipher,plain):
        if d.setdefault(c,p) != p:
            return None
    if len(d)==len(set(d.values())):
        return d

index = defaultdict(list)
with gzip.open(lex, "rt", encoding="utf-8") as f:
    for w in json.load(f):
        if w.isascii() and w.isalpha() and w.islower():
            index[pattern(w)].append(w)

# The first six groups make a phrase. Ignore the (possible) name and last group.
pool = [{}]
for w in sorted(words[:6],key=lambda w:len(index[pattern(w)])):
    options = index[pattern(w)]
    pool = [ext for d in pool for p in options if (ext:=extend(d,w,p))]
    print(w, len(options), "pattern matches,", len(pool), "consistent maps")
    if len(options)<=4:
        print("  candidates", options)
if not pool:
    raise SystemExit("No compatible phrase. Check lexicon version and transcription.")
for d in pool[:5]:
    print(" ".join(words[:6]).translate(str.maketrans(d)))
    print(alpha)
    print("".join({p:c for c,p in d.items()}.get(p,".") for p in alpha))

# Model comparison after recognizing the keyboard structure. No scoring on other lines.
def models():
    for base in (alpha.upper(),alpha.upper()[::-1]):
        for n in range(26):
            yield base[n:]+base[:n]
    for layout in permutations(["QWERTYUIOP","ASDFGHJKL","ZXCVBNM"]):
        for signs in product([1,-1],repeat=3):
            yield "".join(row[::s] for row,s in zip(layout,signs))

possible = {k for k in models() if any(all(k[alpha.index(p)]==c for c,p in d.items()) for d in pool)}
print("Compatible alphabet(s) from 52 direct/reversed shifts and 48 keyboard layouts:",sorted(possible))
if len(possible)!=1:
    raise SystemExit("Not unique")
k = possible.pop()
pred = ct.translate(str.maketrans(k,alpha))
print(pred,end="")
if pred!=(here / "decryption.txt").read_text(encoding="utf-8"):
    raise SystemExit("Mismatch with published mechanical text")
