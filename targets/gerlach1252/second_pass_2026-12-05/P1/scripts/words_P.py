"""words_P.py <P folder>: tie every first-pass word (words1_<P>.tsv: judge word breaks, run-ons joined) to its pass-2 signs and give its
key_v3.1 pass-2 letters. Each first-pass token of the word's span is mapped through the IMAGE_CHECK_<P>.tsv edits to 0, 1 or 2 pass-2
tokens (a removed token gives none, 'SIG SEVEN' gives two); the pass-2 letters are read from <P>_pass2_v31.tsv ('_' for an unknown unit).
Auto status: 'undecided' if a sign of the span is undecided on the image; 'unknown' if an unknown unit ('#', '[...n]') stays in it;
'gone' if every sign was removed (not a word); else 'cand' (a candidate read word: must still be checked as a real word of the text).
Also flags 'linestart': the word runs on over a line end and an image-check row touches a sign of its continued part.
Out: words_<P>.tsv (wid page line judge_word pass1_letters marks pass2_letters auto changed linestart_rows known)."""
import sys, json, re, collections, glob
W = sys.argv[1]; P = json.load(open(f"{W}/config.json"))["P"]
TOK = re.compile(r"\{[^}]*\}|\[[^\]]*\]|\S+")
KEY = {}
for l in open(f"{W}/key_v3_1/key_v3.tsv", encoding="utf-8"):
    if l.startswith("#") or not l.strip(): continue
    f = l.rstrip("\n").split("\t")
    if f[0] != "letter": KEY[f[1]] = f[0]
def rows(fn): return {(r[0], r[1]): TOK.findall(r[2]) for r in (l.split("\t") for l in open(fn, encoding="utf-8").read().split("\n")[1:]) if len(r) > 2}
B1, B2 = rows(f"{W}/ref/BLIND_{P}_pass1.tsv"), rows(f"{W}/BLIND_{P}_pass2.tsv")
IC = [l.rstrip("\n").split("\t") for l in open(f"{W}/IMAGE_CHECK_{P}.tsv", encoding="utf-8")][1:]
ED = {(r[0], r[1], int(r[2])): r for r in IC}
MAP = {}
for key, toks in B1.items():
    m, j = [], 0
    for i, t in enumerate(toks):
        r = ED.get((key[0], key[1], i)); new = r[5] if r else t
        n = 1 if new == t else len(new.split())
        m.append(list(range(j, j + n))); j += n
    assert j == len(B2[key]), key
    MAP[key] = m
L2 = {}
for l in open(f"{W}/{P}_pass2_v31.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) < 4: continue
    sg = [s.split(":") for s in f[3].split()]; toks = B2[(f[0], f[1])]; let = {}; k = 0
    for ti, t in enumerate(toks):
        b = t[:-1] if t.endswith("?") else t
        if b in KEY:
            assert sg[k][0].rstrip("?") == b; let[ti] = sg[k][1]; k += 1
        elif t == "#": let[ti] = "#"
        elif t.startswith("[..."): let[ti] = "_" * int(re.findall(r"\d+", t)[0])
    L2[(f[0], f[1])] = let
known = set()
for fn in glob.glob("/home/claude/gsp/[DEFGHIJM]/reading_*_pass2_body.md"):
    for m in re.finditer(r"^`\d+\.\d+` (.*?)\s*$", open(fn, encoding="utf-8").read(), re.M):
        for w in m.group(1).split():
            if not (w.startswith("<") or w.endswith("?") or "[" in w or "{" in w or "(" in w): known.add(w.lower().replace("v", "u").replace("j", "i"))
fold = lambda s: s.lower().replace("v", "u").replace("j", "i")
out = []
for l in open(f"{W}/words1_{P}.tsv", encoding="utf-8").read().split("\n")[1:]:
    f = l.split("\t")
    if len(f) < 7: continue
    wid, pg, ln, jw, let1, marks, span = f
    sp = [(s.split(":")[0], s.split(":")[1], int(s.split(":")[2])) for s in span.split()]
    seen, t2 = [], []
    for p, L, ti in sp:
        for j in MAP[(p, L)][ti]:
            if (p, L, j) not in seen: seen.append((p, L, j))
    p2 = "".join(L2[(p, L)].get(j, "") for p, L, j in seen)
    und = any(ED.get(x, [""] * 7)[6].endswith("undecided") for x in sp)
    changed = any(x in ED and ED[x][5] != ED[x][3].rstrip("?") and not ED[x][6].endswith("undecided") for x in sp)
    lines = []
    for p, L, ti in sp:
        if (p, L) not in lines: lines.append((p, L))
    ls = [f"{p}.{L}t{ti}" for p, L, ti in sp if len(lines) > 1 and (p, L) != lines[0] and (p, L, ti) in ED]
    st = "undecided" if und else "gone" if not seen else "unknown" if re.search(r"[#_]", p2) else "cand"
    out.append([wid, pg, ln, jw, let1, marks, p2, st, "yes" if changed else "", ";".join(ls), "yes" if fold(p2) in known else ""])
with open(f"{W}/words_{P}.tsv", "w", encoding="utf-8") as fo:
    fo.write("wid\tpage\tline\tjudge_word\tpass1_letters\tmarks\tpass2_letters\tauto\tchanged\tlinestart_rows\tknown\n" + "\n".join("\t".join(r) for r in out) + "\n")
c = collections.Counter(r[7] for r in out)
print(len(out), "words", dict(c), "; cand known", sum(1 for r in out if r[7] == "cand" and r[10]), "cand not known", sum(1 for r in out if r[7] == "cand" and not r[10]),
      "; line-start rows", sum(1 for r in out if r[9]))
