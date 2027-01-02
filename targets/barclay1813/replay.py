"""Barclay to Prevost, 20 May 1813: the numbers of transcription.txt looked up in key.tsv (the 1809 telegraph vocabulary).
650, 808, 1122 and 1555 choose the 2nd, 3rd, 4th or 5th word form of the next number; 1 to 25 are letters.
Full stop (2652) and colon (1125) are not counted as words. Run: python replay.py  (python replay.py --write makes decryption.txt)"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}
DIVIDED = True
POLYPHONY = {}
OP = {"650": 2, "808": 3, "1122": 4, "1555": 5}
STOP = {"2652": ".", "1125": ":"}

def read(name):
    return (HERE / name).read_text(encoding="utf-8")

def key():
    return {r["cipher"]: [f.strip().lower() for f in r["plain"].split("|")] for r in csv.DictReader(read("key.tsv").splitlines(), delimiter="\t")}

def items():
    """(line, numbers, [(piece, value)]) for each cipher word; stops have an empty piece list."""
    k, pend, name = key(), [], ""
    for l in read("transcription.txt").splitlines():
        if not l or l.startswith("#"):
            continue
        lab, *groups = l.split()
        for g in groups:
            nums = re.findall(r"\d+", g)
            if g in STOP:
                yield lab, g, []
                continue
            word = []
            for n in nums:
                if n in OP:
                    pend.append(n)
                    continue
                f = k.get(n, [])
                i = OP[pend[-1]] if pend else 1
                v = f[i - 1] if len(f) >= i and not f[0].startswith("(") else None
                word.append((".".join(pend + [n]), v))
                pend = []
            if word:
                yield lab, g, word

def mechanical():
    return [("letter", [w for _, _, w in items() if w])]

def reading():
    return {"letter": " ".join(re.search(r"⟦([^⟧]+)⟧", read("reading.md")).group(1).split())}

def output():
    out, i, lab0 = ["# output of key.tsv, one cipher word per line: label, numbers, value (# = no value)"], 0, ""
    for lab, g, w in items():
        i = i + 1 if lab == lab0 else 1
        lab0 = lab
        out.append(f"{lab}.{i:02d}\t{g if not w else '-'.join(c for c, _ in w)}\t{STOP[g] if not w else ''.join('#' if v is None else v for _, v in w)}")
    return "\n".join(out) + "\n"

if __name__ == "__main__":
    if "--write" in sys.argv:
        (HERE / "decryption.txt").write_text(output(), encoding="utf-8")
    words = mechanical()[0][1]
    print(" ".join("".join("#" if v is None else v for _, v in w) for w in words))
    print(len(words), "cipher words;", sum(any(v is None for _, v in w) for w in words), "without a value")
