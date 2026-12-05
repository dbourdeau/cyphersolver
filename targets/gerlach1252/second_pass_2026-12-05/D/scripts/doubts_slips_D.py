"""doubts_slips_D.py: list every doubt-marked sign of the frozen batch D BLIND.tsv (doubts_D.tsv) and tie every letter
the first-pass judge marked E or N to the blind sign it came from (slips_D.tsv).
Usage: python3 -I doubts_slips_D.py <G folder>
D judge markup: [x] = E letter, !word = all N, #/_ = N.
Mapping: per line, the judge's segmented reading with marks stripped equals the decode letters (judge's own check,
220/220 lines); '_' in the judge = '#' sign (no letter). Each judged letter k maps to the k-th lettered sign of the
key_v2 decode (D_v2.tsv signs column). A line where the letters do not match is reported and not mapped.
"""
import sys, re, os
W = sys.argv[1]
rows = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/BLIND.tsv", encoding="utf-8")][1:]
rows = [r + [""] * (5 - len(r)) for r in rows if any(x.strip() for x in r)]
out = []
for r in rows:
    toks = r[2].split()
    wi, si = 1, 0
    for ti, t in enumerate(toks):
        if t == ",":
            wi += 1; si = 0; continue
        si += 1
        if re.match(r"^[A-Z0-9=]+\?$", t):
            occ = sum(1 for x in toks[:ti + 1] if x == t)
            out.append([r[0], r[1], t, str(occ), str(ti), f"w{wi}", r[4]])
open(f"{W}/doubts_D.tsv", "w", encoding="utf-8").write("page\tline\ttoken\tocc\ttok_index\tword_no\treader_note\n" + "\n".join("\t".join(x) for x in out) + "\n")
print(len(out), "doubt-marked signs")

dec = {}
for l in open(f"{W}/D_v2.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) >= 4:
        dec[(f[0], f[1])] = [s.rsplit(":", 1) if s.count(":") == 1 else s.split(":")[:2] for s in f[3].split()]
blindtok = {(r[0], r[1]): r[2].split() for r in rows}
J = [l.rstrip("\n").split("\t") for l in open(f"{W}/ref/judge.tsv", encoding="utf-8")][1:]
sl, bad = [], []
for j in J:
    page, ln, seg = j[0].replace("p.", ""), j[1], j[2]
    if int(j[4]) + int(j[5]) == 0:
        continue
    # judged stream: (char, mark) for letters and '_'
    st, mode = [], "S"
    i = 0
    while i < len(seg):
        c = seg[i]
        if c == "[":
            mode = "E"
        elif c == "]":
            mode = "S"
        elif c == "<":
            mode = "N"
        elif c == ">":
            mode = "S"
        elif c == "!":
            mode = "B"  # D judge: !word = every letter of the word N
        elif c.isalpha() or c == "_":
            st.append((c, "N" if mode == "B" else mode))
        elif mode == "B" and c == " ":
            mode = "S"
        i += 1
    letters = [x for x in st if x[0] != "_"]
    signs = dec.get((page, ln), [])
    sletters = "".join(s[1] for s in signs)
    if "".join(c for c, m in letters) != sletters:
        bad.append((page, ln, "".join(c for c, m in letters), sletters)); continue
    # token index of each lettered sign in the blind row
    toks = blindtok[(page, ln)]
    from_key = []
    k = 0
    for ti, t in enumerate(toks):
        if k < len(signs) and t == signs[k][0]:
            from_key.append(ti); k += 1
    for n, ((c, m), s) in enumerate(zip(letters, signs)):
        if m in "EN":
            ti = from_key[n]
            occ = sum(1 for x in toks[:ti + 1] if x == toks[ti])
            sl.append([page, ln, toks[ti], str(occ), str(ti), c, m, seg])
    for c, m in st:
        if c == "_" and m == "N":
            sl.append([page, ln, "#", "", "", "_", "N", seg])
open(f"{W}/slips_D.tsv", "w", encoding="utf-8").write("page\tline\ttoken\tocc\ttok_index\tdecoded_letter\tjudge_mark\tjudge_segmented\n" + "\n".join("\t".join(x) for x in sl) + "\n")
print(len(sl), "judged E/N letters tied to signs;", sum(1 for x in sl if x[6] == "E"), "E,", sum(1 for x in sl if x[6] == "N"), "N")
print("lines not mapped:", bad)
