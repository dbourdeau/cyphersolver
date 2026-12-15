"""targets_P.py <P folder>: image-check targets, built before any image is opened, from the frozen first-pass rows only.
doubts_<P>.tsv: every doubt-marked sign (LABEL?) and every '=?' mark; unknown_<P>.tsv: every '#' / '[...n]' unit (no letter token);
slips_<P>.tsv: every sign inside a judged slip (judge E or N units, units_<P>.tsv, which ties each judge letter to its sign);
targets_<P>.tsv: their union by page, line, token index, with the source(s), the judge word and the reader's note."""
import sys, re, json, collections
W = sys.argv[1]; P = json.load(open(f"{W}/config.json"))["P"]
TOK = re.compile(r"\{[^}]*\}|\[[^\]]*\]|\S+")
B, NOTE = {}, {}
for l in open(f"{W}/ref/BLIND_{P}_pass1.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) > 2: B[(f[0], f[1])] = TOK.findall(f[2]); NOTE[(f[0], f[1])] = f[4] if len(f) > 4 else ""
order = list(B)
WD = {}
for l in open(f"{W}/words1_{P}.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) > 6:
        for s in f[6].split(): WD[tuple(s.split(":")[:2]) + (int(s.split(":")[2]),)] = f[4]
D, UN, S = [], [], []
for (p, L), toks in B.items():
    for i, t in enumerate(toks):
        if t.endswith("?"): D.append((p, L, i, t))
        if t == "#" or t.startswith("[..."): UN.append((p, L, i, t))
for l in open(f"{W}/units_{P}.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) > 5 and f[5] in ("E", "N", "L"): S.append((f[0], f[1], int(f[2]), f[3], f[4], f[5]))
T = collections.OrderedDict()
def add(k, tok, src):
    if k not in T: T[k] = [tok, set()]
    T[k][1].add(src)
for p, L, i, t in D: add((p, L, i), t, "doubt")
for p, L, i, t in UN: add((p, L, i), t, "unknown")
for p, L, i, t, let, m in S: add((p, L, i), t, "slip" + m)
ks = sorted(T, key=lambda k: (order.index(k[:2]), k[2]))
w = lambda fn, hdr, rows: open(f"{W}/{fn}", "w", encoding="utf-8").write(hdr + "\n" + "\n".join("\t".join(map(str, r)) for r in rows) + "\n")
w(f"doubts_{P}.tsv", "page\tline\ttok_index\ttoken", D); w(f"unknown_{P}.tsv", "page\tline\ttok_index\ttoken", UN)
w(f"slips_{P}.tsv", "page\tline\ttok_index\ttoken\tletter_v2\tjudge_mark", S)
w(f"targets_{P}.tsv", "page\tline\ttok_index\ttoken\tsource\tjudge_word\treader_note",
  [(k[0], k[1], k[2], T[k][0], "+".join(sorted(T[k][1])), WD.get(k, ""), NOTE[k[:2]]) for k in ks])
print(len(D), "doubt-marked (incl. =?);", len(UN), "unknown units;", len(S), "slip signs;", len(T), "targets;",
      dict(collections.Counter("+".join(sorted(v[1])) for v in T.values())), "by page", dict(collections.Counter(k[0] for k in T)))
print("slip tokens:", dict(collections.Counter((r[3].rstrip("?"), r[4]) for r in S).most_common(25)))
