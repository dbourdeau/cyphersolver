"""Draft alignment of readers E and F to four_readings.txt (by position only; never by the key).
Per line: tokenise each new reader's letters into units (bracketed alternatives kept as one unit with a doubt mark),
drop struck words and punctuation, add the two interlinear letters the readers reported in their notes, then
compare the line's unit count with four_readings. Lines where the counts agree word by word are mapped directly;
the rest are printed for alignment by hand. Output: data/six_draft.txt (four_readings fields + E + F).
Run: python3 -I align_six.py <round3 folder> <four_readings.txt>"""
import sys, re
O, FOUR = sys.argv[1], sys.argv[2]
LMAP = {f"p29_L{n:02d}": f"P1L{n:02d}" for n in range(1, 17)}
LMAP.update({"p30_L00": "P2L01", "p30_L01": "P2L02", "p30_L02": "P2L03", "p30_L03": "P2L04"})

def read(path):
    out = {}
    for ln in open(path):
        m = re.match(r"(p\d\d_L\d\d):\s*(.*)$", ln.strip())
        if not m or m.group(1) == "p29_L00":
            continue
        words = []
        for tok in m.group(2).split():
            if tok.startswith("{"):
                continue
            units = []
            for g in re.findall(r"\[[^\]]+\]|[A-Za-z?]", tok):
                if g.startswith("["):
                    units.append("[" + g[1:-1].lower() + "]")
                else:
                    units.append(g.lower())
            if units:
                words.append(units)
        out[LMAP[m.group(1)]] = words
    return out

E = read(O + "/helpers/readerE.txt"); F = read(O + "/helpers/readerF.txt")
# interlinear letters reported in both readers' notes: P1L05 word 2 (v above, between 5th and 6th letters),
# P1L13 word 1 (o above, over the 2nd letter); inserted where four_readings.txt places them.
for R in (E, F):
    R["P1L05"][1].insert(5, "v")
    R["P1L13"][0].insert(1, "o")
rows = []
for ln in open(FOUR):
    if ln.startswith("#") or not ln.strip():
        continue
    f = ln.rstrip("\n").split("|")
    rows.append(f)
byline = {}
for f in rows:
    byline.setdefault(f[1].split(".")[0], []).append(f)
out, todo = [], []
for line, fs in byline.items():
    n4 = [len(f[2].split()) for f in fs]
    for name, R in (("E", E), ("F", F)):
        nw = [len(w) for w in R[line]]
        if nw == n4:
            for f, w in zip(fs, R[line]):
                f.append(" ".join(w))
        else:
            todo.append((line, name, n4, nw, [" ".join(w) for w in R[line]]))
            for f in fs:
                f.append("??")
for f in rows:
    out.append("|".join(f[:6] + f[8:10] + f[6:8]))
open(O + "/data/six_draft.txt", "w").write("\n".join(out) + "\n")
for t in todo:
    print(t)
