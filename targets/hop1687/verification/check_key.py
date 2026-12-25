"""Apply key.tsv and homophones.tsv to transcription.tsv, write decryption.txt, and compare with the clear text of the draft.
Run: python3 verification/check_key.py"""
import csv
from pathlib import Path

H = Path(__file__).resolve().parent.parent


def rows(name):
    lines = (H / name).read_text(encoding="utf8").splitlines()
    return list(csv.DictReader((x for x in lines if not x.startswith("#")), delimiter="\t"))


KEY = {int(r["indicator"]): r for r in rows("key.tsv") if r["order"] != "-"}
SAME = {int(r["number"]): int(r["same_as"]) for r in rows("homophones.tsv")}
norm = lambda s: s.lower().replace("v", "u").replace("j", "i").strip(".:")

cur, words, letters, cells = None, [], 0, set()
for r in rows("transcription.tsv"):
    w = ""
    for t in map(int, r["numbers"].split(".")):
        if t < 25:
            cur = t
        else:
            w += KEY[cur][str(SAME.get(t, t))]
            letters += 1
            cells.add((cur, t))
    words.append((w, r["clear"]))
(H / "decryption.txt").write_text(" ".join(w for w, _ in words) + "\n", encoding="utf8")
same = sum(norm(a) == norm(b) for a, b in words)
print(len(words), "words,", letters, "letters,", len(cells), "different indicator-number pairs")
print(same, "words letter for letter as in the clear; the others:")
for i, (a, b) in enumerate(words, 1):
    if norm(a) != norm(b):
        print(" ", i, a, "|", b)
