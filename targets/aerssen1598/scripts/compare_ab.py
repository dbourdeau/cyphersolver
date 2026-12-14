"""Accord passe A (passages.tsv) / passe B aveugle (passe-B-aveugle.tsv), alignement global difflib sur les glyphes normalisés."""
import re, os, difflib
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAPA = {"dd8":"8","kbar":"lscript^","xs":"x","bsign":"b","d":"8","theta^":"8^"}
def nb(t):
    t = t.rstrip("?").replace("'", "")
    return {"delta":"8","delta?":"8","68":"60"}.get(t, t)
A = []
for l in open(os.path.join(D, "transcription/passages.tsv")):
    if l.startswith("#") or not l.strip(): continue
    for tok, v in re.findall(r"(\S+?)=(.*?)(?=\s\S+?=|$)", l.rstrip("\n").split("\t")[4]):
        A.append(nb(MAPA.get(tok, tok)))
B = []
for l in list(open(os.path.join(D, "transcription/passe-B-aveugle.tsv")))[1:]:
    B += [nb(t) for t in l.split("\t")[3].split()]
sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
same = sum(b.size for b in sm.get_matching_blocks())
print(f"A {len(A)} jetons, B {len(B)} jetons, identiques alignés {same} ({same/max(len(A),len(B)):.1%})")
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != "equal": print(op, A[i1:i2], "|", B[j1:j2])
