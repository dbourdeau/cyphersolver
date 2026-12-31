"""Letter 13 counted twice from units_l13.txt: python count_l13.py (writes words_l13.tsv and count_l13.txt).
Key alone: the key gives the word from the group as written; free are only the shapes that this hand does not keep apart
(c/e, o/a, r/v/x, u/v, m/n) and the key's own homophones (s = r or v, u and v = x, v = z). Stricter than the count of 20 Dec
2026, which also let o/u and t/z pass and took some x/z as read. With the clear copy: the word also counts when the copy (m0025-m0026) has it there and the group is
that word but for at most 2 signs changed, missing or extra, and at most half of them (dudout/count-3112/RULE.md, with the
look-alikes of count_l09.py free). A doubtful sign (x?) is never enough for the key alone; for the copy it is taken as written.
A group with a sign that cannot be read (.) is open. '!' = open whatever the distance."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent))
import key
KEYF = {frozenset(p) for p in ("ce", "oa", "rx", "rv", "vx", "uv", "mn")}
COPYF = {frozenset(p) for p in ("ce", "oa", "ou", "au", "rx", "tz", "xz", "uv", "rv", "mn")}
def dist(g, w, free):
    g = g.replace("?", "")
    enc = [key.PLAIN_TO_CIPHER[c] for c in w]
    same = lambda s, cs: any(s == c or frozenset((s, c)) in free for c in cs)
    d = [[i + j if not i * j else 0 for j in range(len(enc) + 1)] for i in range(len(g) + 1)]
    for i in range(1, len(g) + 1):
        for j in range(1, len(enc) + 1):
            d[i][j] = min(d[i-1][j-1] + (0 if same(g[i-1], enc[j-1]) else 1), d[i-1][j] + 1, d[i][j-1] + 1)
    return d[-1][-1]
units, carry = [], None
for line in open(H / "units_l13.txt", encoding="utf-8"):
    if line.startswith("#"): continue
    lab, rest = line.split(": ", 1)
    for t in rest.split():
        if t.startswith("["): continue
        if t.endswith("|"): carry = (lab, t[:-1]); continue
        l = lab
        if t.startswith("|"): t = carry[1] + t[1:]; l = carry[0]
        g, w = t.split("=", 1); w, _, why = w.partition("!")
        units.append((l, g, w, why.replace("_", " ")))
rows, n = [], dict(key=0, copy=0, hole=0)
runs = {}
for l, g, w, why in units:
    if why: s, k = "hole", ""
    elif g in ("ft", "(+)"): s, k = "key", 0
    else:
        k = dist(g, w, KEYF) + g.count("?"); c = dist(g, w, COPYF)
        s = "key" if k == 0 else "copy" if c <= 2 and 2 * c <= len(w) else "hole"
        if s == "hole": why = f"{c} signs from the word"
    n[s] += 1; runs.setdefault(l[0], dict(key=0, copy=0, hole=0))[s] += 1
    rows.append((l, g, w.replace("_", " "), s, k, why))
with open(H / "words_l13.tsv", "w", encoding="utf-8", newline="\n") as f:
    f.write("no\tline\tgroup\tword\tcounted\tsigns_off_key\tnote\n")
    for i, r in enumerate(rows, 1): f.write("\t".join(map(str, (i, *r))) + "\n")
N = len(rows); got = n["key"] + n["copy"]
doubt = sum(1 for r in rows if r[3] == "copy" and "?" in r[1])
wide = sum(1 for r in rows if not r[5] and r[1] not in ("ft", "(+)") and "?" not in r[1] and dist(r[1], r[2].replace(" ", ""), COPYF) == 0) + sum(1 for r in rows if r[1] in ("ft", "(+)"))
out = [f"run {r}: {sum(v.values())} groups, key {v['key']}, copy {v['copy']}, holes {v['hole']}" for r, v in runs.items()]
out += [f"hole: {r[0]} {r[1]} ({r[2]}): {r[5]}" for r in rows if r[3] == "hole"]
out += [f"letter 13: {N} cipher groups; key alone {n['key']} ({n['key']/N:.3f}); clear copy {n['copy']}; holes {n['hole']}; key or copy {got} ({got/N:.3f}); bar {-(-95*N//100)}",
        f"of the {n['copy']} from the copy, {doubt} have a doubtful sign; without them {got-doubt} ({(got-doubt)/N:.3f})",
        f"key alone with every look-alike of 20 Dec 2026 free (o/u, t/z, x/z too): {wide} ({wide/N:.3f})"]
(H / "count_l13.txt").write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n"); print("\n".join(out))
