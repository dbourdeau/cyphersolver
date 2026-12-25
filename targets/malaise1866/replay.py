"""Vigenere, key word and alphabet from key.tsv. The dot in the transcription is one lost letter: it takes one key letter and
stays open ([.]). Run: python replay.py [--write]   mechanical() and reading() are for docs/_replay.py."""
import csv, sys
from pathlib import Path
H = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}
K = {r["item"]: r["value"] for r in csv.DictReader((H / "key.tsv").read_text(encoding="utf-8").splitlines(), delimiter="\t")}
A, W = K["alphabet"], K["keyword"].lower()

def words():
    i, out = 0, []
    for line in (H / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("#"): continue
        for word in line.split():
            w = []
            for ch in word:
                w.append((ch, None if ch == "." else A[(A.index(ch) - A.index(W[i % len(W)])) % len(A)]))
                i += 1
            out.append(w)
    return out

def mechanical():
    # the lost letter is no sign on the sheet, so it is left out here
    return [("w1708_268", [[(c, v) for c, v in w if c != "."] for w in words()])]

def reading():
    text = (H / "reading.md").read_text(encoding="utf-8").split("## Reading", 1)[1]
    return {"w1708_268": " ".join(text.split())}

if __name__ == "__main__":
    out = " ".join("".join("[.]" if v is None else v for _, v in w) for w in words())
    print(out)
    if "--write" in sys.argv: (H / "decryption.txt").write_text(out + "\n", encoding="utf-8")
