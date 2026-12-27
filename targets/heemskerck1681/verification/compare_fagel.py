"""Compares the numbers of transcription.txt (Amsterdam) with fagel_copies.txt, and decodes fagel_copies.txt with key.tsv. python3 compare_fagel.py (from the folder above: python3 verification/compare_fagel.py)"""
import csv, difflib, re
K = {r["group"]: r for r in csv.DictReader(open("key.tsv"), delimiter="\t")}
def rd(f, pre):
    o = []
    for l in open(f):
        if l[:1] != "#" and l.startswith(pre): o += re.sub(r"\{[^}]*\}", " ", l.split("\t")[1]).split()
    return o
for name, a, b in (("27 June 1681", ("115",), ("82R",)), ("7 August 1681", ("127", "128"), ("91R", "92L"))):
    A = [g.rstrip("?") for g in rd("transcription.txt", a)]; F = rd("fagel_copies.txt", b)
    same = 0; out = []
    for o, i, j, k, l in difflib.SequenceMatcher(None, A, F, autojunk=False).get_opcodes():
        if o == "equal": same += j - i
        else: out.append(f"{' '.join(g or '(lost)' for g in A[i:j]) or '-'} | {' '.join(F[k:l]) or '-'}")
    print(f"{name}: Amsterdam {len(A)} groups, Fagel {len(F)}; {same} the same in the same order")
    print("  Amsterdam | Fagel: " + "; ".join(out))
    s = ""; prev = "word"
    for g in F:
        kind = K[g]["kind"] if g in K else "?"
        s += (" " if kind == "word" or prev == "word" else "") + (K[g]["value"] if g in K else f"<{g}>"); prev = kind
    print("  decode of the Fagel numbers:" + s)
