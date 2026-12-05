"""doubts_slips_N.py <N folder>: doubts_N.tsv (every doubt-marked sign of the frozen first-pass BLIND.tsv, and every '=?' mark),
slips_N.tsv (every sign inside a judged slip) and unknown_N.tsv (every '#' unit: judged N with no letter token).
Batch N's judge.tsv (unlike D/E [x], H numbered notes, M per-letter case) marks slips per WORD: a word not wholly S is followed by
its per-letter marks in brackets, e.g. 'dcein[SESSS]'; a word with no brackets is all S. The judge's letters (brackets removed)
equal the key_v2 letters of the line's lettered signs (judge's own check; asserted here), so each E or N letter is tied to its
sign by position; '#' to the line's '#' token by position. Bracket length = the word's letter count (asserted)."""
import sys, re
W = sys.argv[1]
KEY = {}
for l in open(f"{W}/key_v3_1/key_v3.tsv", encoding="utf-8"):
    if l.startswith("#") or not l.strip(): continue
    f = l.rstrip("\n").split("\t")
    if f[0] != "letter": KEY[f[1]] = f[0]
rows = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/BLIND.tsv", encoding="utf-8")][1:]
rows = [r + [""] * (5 - len(r)) for r in rows if any(x.strip() for x in r)]
B = {(r[0], r[1]): r for r in rows}
def occ(toks, ti): return sum(1 for t in toks[:ti + 1] if t == toks[ti])
D, U = [], []
for r in rows:
    toks = r[2].split(); wi = 1
    for ti, t in enumerate(toks):
        if t == ",": wi += 1; continue
        if t.endswith("?"):
            D.append([r[0], r[1], t, str(occ(toks, ti)), str(ti), f"w{wi}", r[4]])
        if t == "#":
            U.append([r[0], r[1], t, str(occ(toks, ti)), str(ti), f"w{wi}", r[4]])
open(f"{W}/doubts_N.tsv", "w", encoding="utf-8").write("page\tline\ttoken\tocc\ttok_index\tword_no\treader_note\n" + "\n".join("\t".join(x) for x in D) + "\n")
open(f"{W}/unknown_N.tsv", "w", encoding="utf-8").write("page\tline\ttoken\tocc\ttok_index\tword_no\treader_note\n" + "\n".join("\t".join(x) for x in U) + "\n")
eqq = sum(1 for r in rows for t in r[2].split() if t == "=?")
J = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/judge.tsv", encoding="utf-8")][1:]
S, bad, tE, tN, nl = [], [], 0, 0, 0
for j in J:
    p, L, seg = j[0].replace("p.", ""), j[1], j[2]
    toks = B[(p, L)][2].split()
    u = [(ti, KEY[t.rstrip("?")] if t.rstrip("?") in KEY else "#") for ti, t in enumerate(toks) if t.rstrip("?") in KEY or t == "#"]
    let, marks, wl = [], [], []
    for w in seg.split():
        m = re.fullmatch(r"([^\[\]]*)(?:\[([SEN]+)\])?", w); assert m, (p, L, w)
        lw = [c for c in m.group(1) if c.isalpha() or c == "#"]
        mk = list(m.group(2)) if m.group(2) else ["S"] * len(lw)
        assert len(mk) == len(lw), (p, L, w)
        let += lw; marks += mk; wl += [w] * len(lw)
    if "".join(c.lower() for c in let) != "".join(x[1] for x in u): bad.append((p, L)); continue
    nl += 1; e = n = 0
    for k, (c, mk) in enumerate(zip(let, marks)):
        if mk in "EN":
            ti = u[k][0]; e += mk == "E"; n += mk == "N"
            S.append([p, L, toks[ti], str(occ(toks, ti)), str(ti), c.lower(), mk, f"judge word {wl[k]}"])
    if (e, n) != (int(j[4]), int(j[5])): bad.append((p, L, "counts", e, n, j[4], j[5]))
    tE += e; tN += n
open(f"{W}/slips_N.tsv", "w", encoding="utf-8").write("page\tline\ttoken\tocc\ttok_index\tdecoded_letter\tjudge_mark\twhy\n" + "\n".join("\t".join(x) for x in S) + "\n")
print(len(D), "doubt-marked signs;", eqq, "'=?' marks;", len(U), "'#' units;", len(S), "slip signs:", tE, "E +", tN, "N; judge lines checked", nl, "; judge/BLIND mismatches:", bad)
