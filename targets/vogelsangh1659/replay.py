"""Vogelsangh to De Witt, 13 September 1659 and 29 March 1660. Each line of transcription.txt is one cipher word; its numbers are looked up
in key.tsv under the setting letter. Run: python replay.py [--write]   (--write rewrites key.tsv and decryption.txt)
Rule: in the alphabet abcdefghiklmnopqrstvwxyz the setting letter is 90, the next letter 89, and so on round; numbers 24 apart are the same letter."""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}
ALPHABET = "abcdefghiklmnopqrstvwxyz"

def rule(k, n):
    return ALPHABET[(ALPHABET.index(k.lower()) + 90 - n) % 24]

def groups():
    out = []
    for s in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if s.strip() and not s.startswith("#"):
            label, k, *nums = s.split()
            out.append((label, k, nums))
    return out

def key():
    rows = csv.DictReader((HERE / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t")
    return {r["cipher"]: r["plain"] for r in rows}

LABELS = list(dict.fromkeys(l.split(".")[0] for l, _, _ in groups()))

def mechanical():
    table = key()
    res = {lab: [] for lab in LABELS}
    for lab, k, nums in groups():
        res[lab.split(".")[0]].append([(f"{k}.{n}", table.get(f"{k}.{n}")) for n in nums])
    return [(lab, res[lab]) for lab in LABELS]

def reading():
    spans = re.findall(r"⟦([^⟧]+)⟧", (HERE / "reading.md").read_text(encoding="utf-8"))
    return {lab: " ".join(s.split()) for lab, s in zip(LABELS, spans)}

if __name__ == "__main__":
    if "--write" in sys.argv:
        seen = sorted({(k, int(n)) for _, k, nums in groups() for n in nums})
        (HERE / "key.tsv").write_text("cipher\tplain\tnote\n" + "".join(f"{k}.{n}\t{rule(k, n)}\tsetting {k}: 90 = {k.lower()}, counting down\n" for k, n in seen), encoding="utf-8")
        table = key()
        rows = [f"{lab}\t{k}\t{' '.join(nums)}\t{''.join(table[f'{k}.{n}'] for n in nums)}" for lab, k, nums in groups()]
        (HERE / "decryption.txt").write_text("# key output per cipher word: label, setting, numbers, letters given by key.tsv (nothing corrected)\n" + "\n".join(rows) + "\n", encoding="utf-8")
    for lab, words in mechanical():
        print(lab, " ".join("".join(v or "#" for _, v in w) for w in words))
