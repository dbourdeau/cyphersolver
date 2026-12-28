"""Write docs/reveal/jeannin1607.json: rows 9-11 of f. 86r (view 148) decoded sign by sign with the extended key.

    python targets/jeannin1607/recount/mk_reveal.py
"""
import json, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
A = H.parent / "attempt_fauxnatty"
sys.path.insert(0, str(A / "tools"))
from decode import load, rows, values
key = load([A / "key_chart.tsv", A / "key_added.tsv", H / "key_project.tsv"]); key["90^"] = "nauire"
kind = {}
for fn in ("key_chart.tsv", "key_added.tsv"):
    for l in (A / fn).read_text(encoding="utf-8").splitlines():
        f = l.split("\t")
        if len(f) > 2 and not l.startswith("#"): kind[f[0].rstrip("*")] = f[2]
sig = dict(rows(A / "signs.txt"))
refs = [r for r in sig if r.startswith("148.")]
vals = values([t for r in refs for t in sig[r]], key)
holes = {l.split("\t")[0] for l in (H / "holes.tsv").read_text(encoding="utf-8").splitlines()[1:]}
words = {m[1]: m[2] for l in (A / "words" / "v148.txt").read_text(encoding="utf-8").splitlines() if (m := re.match(r"v(\d+\.\d+)\s*\|\s*(.*)", l))}
i, toks = 0, []
for r in refs:
    T = sig[r]; V = vals[i:i + len(T)]; i += len(T)
    if r not in ("148.09", "148.10", "148.11"): continue
    for part in words[r].split():
        m = re.fullmatch(r"(\d+)(?:-(\d+))?=(.+)", part); a, b, w = int(m[1]), int(m[2] or m[1]), m[3]
        hole, first = f"{r}.{a}" in holes, not w.startswith("~")
        for t, x in zip(T[a - 1:b], V[a - 1:b]):
            if not x: continue
            lab = t.rstrip("?")
            cls = "unk" if "[" in x else "unc" if hole else "code" if kind.get(lab) in ("code", "word") else ""
            d = {"g": lab, "p": "?" if "[" in x else x, "cls": cls}
            if first: d["w"] = 1; first = False
            toks.append(d)
out = {"slug": "jeannin1607", "anchor": "verification", "title": "Villeroy, 15 June 1607, f. 86r: three cipher lines run through the key",
       "caption": "Rows 9 to 11 of f. 86r (view 148) as transcribed in attempt_fauxnatty/signs.txt, decoded sign by sign with System A as extended (George Lasry's chart, the published additions, the values set from the gloss and dotted 68 from the order of the code), and nothing else. Letters and codes are joined into words as the clerk's word division gives them. A sign marked uncertain belongs to a word counted as a hole (a clerk's slip here: au and y for aux).",
       "unit": "signs", "key_note": "attempt_fauxnatty/key_chart.tsv, key_added.tsv and recount/key_project.tsv; holes from recount/holes.tsv", "tokens": toks}
p = H.parent.parent.parent / "docs" / "reveal" / "jeannin1607.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(toks), "tokens:", "".join((" " if t.get("w") else "") + t["p"] for t in toks))
