"""Build key.tsv from the letters written at the time under the groups of three telegrams (witnesses.tsv).

A cell is (row of tens digits, units digit); the rows are {1,6,7}, {2,5,8}, {3,4,9}. A cell takes the letter most often
written under its groups. A group seen with that letter is "gloss"; the other groups of the cell are "row extension":
nobody saw them glossed, they follow from the row rule. The three-row form is Andrew Beling's observation on the UDLAP
1910 telegrams (zuniga1910, PR #5173; PR #5221); the values here come from the glosses only.

Usage:
    python derive_key.py           write key.tsv
    python derive_key.py --check   rebuild and compare, and check the hash of the table frozen before measurement 2
"""
import collections, csv, hashlib, pathlib, sys

H = pathlib.Path(__file__).resolve().parent
ROWS = {"A": "167", "B": "258", "C": "349"}
FROZEN = "9a703050142cc71848f562b1f33814b4ed010a499e00f91f8d45c55d9a8598ce"      # sha256, freeze.hash.txt


def row(c):
    return next(k for k, v in ROWS.items() if c[0] in v)


def witnesses():
    t = (H / "witnesses.tsv").read_text(encoding="utf-8")
    return list(csv.DictReader([l for l in t.splitlines() if l[:1] != "#"], delimiter="\t"))


def build(folios):
    """[(group, letter, row, unit, places with that letter, places with another letter)] from the given folios."""
    ev = collections.defaultdict(list)
    for f in folios:
        for r in witnesses():
            if r["folio"] == f and r["pos"] != "-" and r["gloss"] and "?" not in r["gloss"]:
                ev[r["cipher"]].append((r["gloss"], f"{f}:{r['pos']}"))
    cell = collections.defaultdict(collections.Counter)
    for c, l in ev.items():
        for g, _ in l:
            cell[(row(c), c[1])][g] += 1
    home = collections.defaultdict(collections.Counter)
    for k, cn in cell.items():
        for g, n in cn.items():
            home[g][k] += n
    best = {}
    for k, cn in cell.items():                       # one stray gloss contradicted elsewhere does not open a cell
        g = cn.most_common(1)[0][0]
        if home[g].most_common(1)[0][0] == k:
            best[k] = g
    assert len(set(best.values())) == len(best)
    out = []
    for (rw, u), g in sorted(best.items()):
        for t in ROWS[rw]:
            e = ev.get(t + u, [])
            out.append((t + u, g, rw, u, [p for x, p in e if x == g], [f"{p}(gloss {x})" for x, p in e if x != g]))
    return out


def frozen_table(rows):
    """The table in the exact form that was hashed before measurement 2 (French column names)."""
    o = ["groupe\tlettre\trangee\tunite\tstatut\tprovenance\tgloses contraires"]
    for c, g, rw, u, ok, ko in rows:
        o.append("\t".join([c, g, rw, u, "atteste" if ok else "etendu", " ".join(ok) or "deduit de la rangee",
                            " ".join(ko).replace("gloss ", "glose ")]))
    return "\n".join(o) + "\n"


def key_tsv(rows):
    o = ["# Letter table of the Diaz-Gomez telegrams, 1910. 72 groups in 24 cells: tens digits in three rows {1,6,7}, {2,5,8}, {3,4,9}, units digit = column.",
         "# basis: gloss = the letter is written under this very group at the time (places: folio:position in witnesses.tsv);",
         "#        row extension = never seen glossed, follows from the row rule.",
         "# Not in the table, hypotheses only (one occurrence each): 72 = x, 96 = ch. Empty cells: A2, A8, B0, C0, C1, C6.",
         "cipher\tplain\tbasis\trow\tunit\tplaces\tcontrary_gloss"]
    for c, g, rw, u, ok, ko in sorted(rows):
        o.append("\t".join([c, g, "gloss" if ok else "row extension", rw, u, " ".join(ok) or "-", " ".join(ko) or "-"]))
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    rows = build(["4787", "4408", "4581"])
    n = sum(1 for r in rows if r[4])
    if "--check" in sys.argv:
        assert (H / "key.tsv").read_text(encoding="utf-8") == key_tsv(rows), "key.tsv differs from the witnesses"
        got = hashlib.sha256(frozen_table(rows).encode("utf-8")).hexdigest()
        assert got == FROZEN, "not the table frozen before measurement 2"
        assert (len(rows), n) == (72, 56)
        print(f"key.tsv: 72 of 72 groups rebuilt from witnesses.tsv ({n} gloss, {len(rows) - n} row extension); same table as the one hashed before measurement 2")
    else:
        (H / "key.tsv").write_text(key_tsv(rows), encoding="utf-8")
        print("wrote key.tsv")
