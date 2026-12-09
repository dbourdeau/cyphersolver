"""Build settled transcriptions of R5520 and R5541 from blindA, blindB and the settler's decisions
(settleAB_<rec>_decisions.tsv, decided on the image without any key). Agreeing positions keep the shared label
(any '?' kept if either reader marked doubt); differing positions take the decision; 'none' drops the position."""
import csv, sys
from compare import load, align, base


def main(rec):
    A = load(f"blindA/{rec}_blindA.txt"); B = load(f"blindB/{rec}_blindB.txt")
    dec = {}
    for r in csv.DictReader(open(f"settleAB_{rec}_decisions.tsv"), delimiter="\t"):
        dec[(r["line"], r["a_index"], r["b_index"])] = r["decision"].strip()
    out = [f"# {rec}: settled transcription (blindA + blindB, differences decided on the image by a third reader; build_settled_AB.py)"]
    n = missing = 0
    for tag in sorted(A):
        a, b = A[tag], B.get(tag, [])
        toks = []
        for i, j in align(a, b):
            if i is not None and j is not None and base(a[i][0]) == base(b[j][0]):
                t = a[i][0] if a[i][0].endswith("?") else b[j][0]
                toks.append(t)
                continue
            d = dec.get((tag, str(i), str(j)))
            if d is None:
                missing += 1; d = "?"
            if d.lower() == "none":
                continue
            toks.append(d)
        n += len(toks)
        out.append(f"{tag} " + " ".join(toks))
    open(f"{rec}_settled.txt", "w").write("\n".join(out) + "\n")
    print(rec, "signs", n, "undecided", missing)


if __name__ == "__main__":
    for r in sys.argv[1:]:
        main(r)
