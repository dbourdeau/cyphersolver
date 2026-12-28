"""Key rebuild check, 28 Dec 2026 (this project): do the values seen at one place fit the order of the nomenclator?

    python targets/jeannin1607/recount/structure.py

The code part of System A is laid out by initial letter: barred numbers 21-27 are g-words, 38-52 i/j, 53-58 l,
68-77 m, 84-87 n, 94-98 o; dotted numbers 59-83 are a-words and 84-89 b-words; dotted letters are e-words (one f);
letters with a comma are c/d words. Only values the contributor counts as corroborated (or Lasry's chart and the
EscalatorStudios additions) build the blocks. Each value seen once is then placed by its number between its nearest
corroborated neighbours: it passes when its initial letter (i = j, u = v) is the initial of one of them. Values
outside a numbered or comma series cannot be tested this way and are listed as such. The test uses no gloss.
"""
import pathlib, re

A = pathlib.Path(__file__).resolve().parent.parent / "attempt_fauxnatty"
key = {}
for name in ("key_chart.tsv", "key_added.tsv"):
    for l in (A / name).read_text(encoding="utf-8").splitlines():
        f = l.split("\t")
        if l.startswith("#") or len(f) < 4 or f[0] == "label":
            continue
        lab, val, kind = f[0].rstrip("*"), f[1].split("|")[0], f[2]
        st = f[3] if name == "key_added.tsv" else "chart"
        if "<" in val or kind not in ("code", "word") or not val:
            if name == "key_added.tsv" and st == "single" and kind == "code":
                pass
            elif "<" in val:
                st = "single"; val = val.strip("<>?")
            else:
                continue
        if lab in key and st != "single":
            key[lab] = (val, st); continue
        key.setdefault(lab, (val, st)) if st == "single" else key.__setitem__(lab, (val, st))
ini = lambda w: {"j": "i", "v": "u"}.get(w[0].lower(), w[0].lower())
series = {"barred number": r"(\d+)\^", "dotted number": r"(\d+)\.\.", "dotted letter": r"([a-zA-Z]+)\.\.", "letter + comma": r"([a-zA-Z]+)Comma"}
tested = passed = 0
for sname, pat in series.items():
    items = [(m[1], lab, v, st) for lab, (v, st) in key.items() if (m := re.fullmatch(pat, lab))]
    sure = [x for x in items if x[3] != "single"]
    print(f"\n{sname}: corroborated " + ", ".join(f"{x[1]}={x[2]}" for x in sorted(sure, key=lambda x: (len(x[0]), x[0]))))
    for n, lab, v, st in items:
        if st != "single":
            continue
        if n.isdigit():
            lo = [x for x in sure if int(x[0]) <= int(n)]; hi = [x for x in sure if int(x[0]) >= int(n)]
            nb = ([max(lo, key=lambda x: int(x[0]))] if lo else []) + ([min(hi, key=lambda x: int(x[0]))] if hi else [])
            want = {ini(x[2]) for x in nb}
            where = " / ".join(f"{x[1]}={x[2]}" for x in nb)
        else:                                         # unnumbered series: the initials the series holds
            want = {ini(x[2]) for x in sure}
            where = "series initials " + "".join(sorted(want))
        ok = ini(v) in want
        tested += 1; passed += ok
        print(f"  {lab}={v}: between {where} -> {'fits' if ok else 'does not fit'}")
print(f"\n{passed} of {tested} single values fit the order of their series")
