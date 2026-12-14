"""doubts_slips_M.py <M folder>: doubts_M.tsv (every doubt-marked sign of the frozen first-pass BLIND.tsv, and every '=?' mark),
slips_M.tsv (every sign inside a judged slip) and unknown_M.tsv (every '#' unit: judged N with no letter token).
Batch M's judge.tsv marks slips per letter: segmented_reading lowercase = S, UPPERCASE = E, '#' = N, '-' = word continues.
Its letters (case folded) equal the key_v2 letters of the line's lettered signs (judge's own check; asserted here), so each
uppercase letter is tied to its sign by position; each '#' to the line's '#' token by position."""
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
open(f"{W}/doubts_M.tsv", "w", encoding="utf-8").write("page\ttoken\tline\n".replace("page\ttoken\tline", "page\tline\ttoken\tocc\ttok_index\tword_no\treader_note") + "\n".join("\t".join(x) for x in D) + "\n")
open(f"{W}/unknown_M.tsv", "w", encoding="utf-8").write("page\tline\ttoken\tocc\ttok_index\tword_no\treader_note\n" + "\n".join("\t".join(x) for x in U) + "\n")
eqq = sum(1 for r in rows for t in r[2].split() if t == "=?")
J = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/judge.tsv", encoding="utf-8")][1:]
S, bad, tE, tN = [], [], 0, 0
for j in J:
    p, L, seg = j[0].replace("p.", ""), j[1], j[2]
    toks = B[(p, L)][2].split()
    u = [(ti, KEY[t.rstrip("?")] if t.rstrip("?") in KEY else "#") for ti, t in enumerate(toks) if t.rstrip("?") in KEY or t == "#"]
    let = [c for c in seg if c.isalpha() or c == "#"]
    if "".join(c.lower() for c in let) != "".join(x[1] for x in u): bad.append((p, L)); continue
    e = n = 0
    # word of each letter (judge segmentation) for the note
    words = re.findall(r"[A-Za-z#]+", seg); wpos = []
    for w in words: wpos += [w] * len(w)
    for k, c in enumerate(let):
        if c.isupper() or c == "#":
            ti = u[k][0]; mark = "N" if c == "#" else "E"; e += mark == "E"; n += mark == "N"
            S.append([p, L, toks[ti], str(occ(toks, ti)), str(ti), c.lower(), mark, f"judge word {wpos[k]}"])
    if (e, n) != (int(j[4]), int(j[5])): bad.append((p, L, "counts", e, n, j[4], j[5]))
    tE += e; tN += n
open(f"{W}/slips_M.tsv", "w", encoding="utf-8").write("page\tline\ttoken\tocc\ttok_index\tdecoded_letter\tjudge_mark\twhy\n" + "\n".join("\t".join(x) for x in S) + "\n")
print(len(D), "doubt-marked signs;", eqq, "'=?' marks;", len(U), "'#' units;", len(S), "slip signs:", tE, "E +", tN, "N; judge/BLIND mismatches:", bad)
