"""Write targets/jeannin1607/validation.tsv (docs/_validate.py pairs) from the second transcription and the recount.

    python targets/jeannin1607/recount/mk_validation.py

Each cipher sign of attempt_fauxnatty/signs.txt in text order, with the key value it carries (key_chart.tsv,
key_added.tsv, recount/key_project.tsv); the signs of a word that recount/holes.tsv lists as a hole are '?'.
Cancelled signs and cancel marks are left out; nulls are '-'; repeat signs, which take the value of the sign before them, are '?'. Clear text is left out.
"""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
A = HERE.parent / "attempt_fauxnatty"
sys.path.insert(0, str(A / "tools"))
from decode import load, rows, values
SETTLED = {"148.10.4": ("yFour?", "yFour")}   # as in recount.py

key = load([A / "key_chart.tsv", A / "key_added.tsv", HERE / "key_project.tsv"])
key["90^"] = "nauire"
sig = dict(rows(A / "signs.txt"))
for place, (old, new) in SETTLED.items():
    v, r, s = place.split(".")
    t = sig[f"{v}.{r}"]; assert t[int(s) - 1] == old; t[int(s) - 1] = new
holes = {l.split("\t")[0] for l in (HERE / "holes.tsv").read_text(encoding="utf-8").splitlines()[1:]}
nulls = {l.split("\t")[0] for l in (A / "key_added.tsv").read_text(encoding="utf-8").splitlines() if l.count("\t") >= 2 and l.split("\t")[2] == "null"}
repeats = {l.split("\t")[0].rstrip("*") for name in ("key_chart.tsv", "key_added.tsv") for l in (A / name).read_text(encoding="utf-8").splitlines() if l.count("\t") >= 2 and l.split("\t")[2] == "repeat"}
LET = {"villeroy": [148, 149, 150, 151, 152], "henri": list(range(192, 202))}
out = ["# model: fr-1750-nospace", "# source: attempt_fauxnatty/signs.txt, words/, key files; holes from recount/holes.tsv (recount/mk_validation.py)",
       "# note: fr-1750-nospace because the corpus of fr-1600-letters (archive.org download servers) is refused by this session; one sign per line; repeat signs (loopCross, mR) are left out as '?'; '?' = sign of a word counted as a hole; '-' = null"]
for vs in LET.values():
    refs = [r for r in sig if int(r[:3]) in vs]
    vals = values([t for r in refs for t in sig[r]], key)
    i = 0; flat = []
    for r in refs:
        flat.append((r, sig[r], vals[i:i + len(sig[r])])); i += len(sig[r])
    hole_open = False
    for r, toks, vv in flat:
        words = {}
        for l in (A / "words" / f"v{r[:3]}.txt").read_text(encoding="utf-8").splitlines():
            m = re.match(r"v(\d+\.\d+)\s*\|\s*(.*)", l)
            if m: words[m[1]] = m[2]
        for part in words.get(r, "").split():
            m = re.fullmatch(r"(\d+)(?:-(\d+))?=(.+)", part)
            if not m: continue
            a, b, w = int(m[1]), int(m[2] or m[1]), m[3]
            if w in ("clear", "0", "0?"): continue
            ref = f"{r}.{a}"
            if w.startswith("~"): hole = hole_open
            else: hole = ref in holes; hole_open = hole
            for t, x in zip(toks[a - 1:b], vv[a - 1:b]):
                lab = t.rstrip("?")
                if x is None or x == "": continue
                if lab in nulls: out.append(f"{lab}\t-"); continue
                if lab in repeats: out.append(f"{lab}\t?"); continue      # a repeat sign carries the letter before it: left out
                out.append(f"{lab}\t{'?' if hole or '[' in x else x}")
(HERE.parent / "validation.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 3, "signs")
