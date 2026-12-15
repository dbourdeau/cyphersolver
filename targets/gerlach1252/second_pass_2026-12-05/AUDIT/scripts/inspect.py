"""inspect.py: read-only. For every read word: is it a whole word of the pass-2 decode (key_v3.1) of its line, or a word broken at
the line end joined with the next line's first word (or the previous line's last word joined with it)? Also corpus frequency of the
read form over all eight frozen bodies. -> inspect_all.tsv"""
import re, sys, collections
sys.path.insert(0, '/home/claude/gsp/AUDIT/scripts')
G = '/home/claude/gsp'
def norm(s): return re.sub(r"[^a-z]", "", s.lower()).replace("v", "u")
DEC = {}
for b in "DEFGHJMI":
    d = {}
    for l in open(f"{G}/{b}/{b}_pass2_v31.tsv", encoding="utf-8").read().split("\n")[1:]:
        f = l.split("\t")
        if len(f) >= 3: d[(f[0], int(f[1][1:]))] = f[2]
    DEC[b] = d
def forms(b, p, ln):
    d = DEC[b]; a = d.get((p, ln), "").split(); nx = d.get((p, ln + 1), "").split(); pv = d.get((p, ln - 1), "").split()
    S = {norm(w) for w in a}
    if a and nx: S.add(norm(a[-1] + nx[0]))
    if a and nx and len(nx) > 1: S.add(norm(a[-1] + nx[0] + nx[1]))
    if pv and a: S.add(norm(pv[-1] + a[0]))
    return S, " ".join(a) + " | " + " ".join(nx)
rows = [l.rstrip("\n").split("\t") for l in open(f"{G}/AUDIT/scripts/cands_all.tsv", encoding="utf-8")][1:]
freq = collections.Counter(norm(r[3]) for r in rows)
out = []
for r in rows:
    S, ctx = forms(r[0], r[1], int(r[2]))
    rd = norm(r[3])
    whole = rd in S
    out.append(r + ["whole" if whole else ("substr" if rd in norm(ctx) else "absent"), str(freq[rd]), ctx])
with open(f"{G}/AUDIT/scripts/inspect_all.tsv", "w", encoding="utf-8") as f:
    f.write("batch\tpage\tline\tread\tref\tkind\tdecoded_p1\ttarget\tauto\tcol8\tcol9\tM/P\tin_decode\tfreq\tdecode_line|next\n")
    for o in out: f.write("\t".join(o) + "\n")
c = collections.Counter((o[0], o[12]) for o in out); print(sorted(c.items()))
for o in out:
    if o[12] != "whole": print(o[0], f"{o[1]}.{o[2]}", o[3], "| ref", o[4], "|", o[12], "|", o[14][:110])
