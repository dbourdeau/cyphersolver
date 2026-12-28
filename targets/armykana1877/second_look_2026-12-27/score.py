"""Score the blind sign readers. Usage: python3 -I -B score.py answers.tsv plates_key.json"""
import json, sys, unicodedata
key = {int(k): v for k, v in json.load(open(sys.argv[2], encoding="utf8")).items()}
A = {}
for l in open(sys.argv[1], encoding="utf8"):
    if l[0] != "#":
        r, v = l.rstrip("\n").split("\t"); A[r] = dict(enumerate(v.split(), 1)); assert len(A[r]) == len(key), (r, len(A[r]))
base = lambda s: unicodedata.normalize("NFD", s)[0]
sheet = lambda s: s[0]
valid = {}
for s in sorted({sheet(v[0]) for v in key.values()}):
    ctl = [n for n, v in key.items() if sheet(v[0]) == s and not v[1].startswith("T:")]
    for r in A:
        ok = sum(A[r][n][0] == base(key[n][1]) for n in ctl); valid[s, r] = ok / len(ctl) >= .85
        print(f"controls {s} {r}: {ok}/{len(ctl)}", "valid" if valid[s, r] else "DROPPED")
for n, (s, t) in sorted(key.items(), key=lambda x: x[1][1]):
    if not t.startswith("T:"): continue
    v = [A[r][n] for r in A if valid[sheet(s), r]]; first = [a[0] for a in v]; best = max(set(first), key=first.count)
    ok = len(v) > 1 and first.count(best) >= 2 and not any(a[0] != best and a[2] == "s" for a in v)
    print(f"{t[2:]:9} box {n:2}", *[A[r][n] for r in A], "->", best if ok else "open")
