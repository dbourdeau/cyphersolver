"""Apply key.tsv to transcription/*.txt. The first four figures of a group are two pairs; the fifth is padding.

python decode.py            writes decryption/*.txt and prints the counts
python decode.py --check    compares with the files on disk
Unknown or damaged pairs are printed as <..>. The group 91919 opens every telegram and is left out. No. 942 is decoded from
the majority of its three receptions, pair by pair (the first reception where they all differ).
"""
import csv, re, sys
from collections import Counter
from pathlib import Path
H = Path(__file__).resolve().parent
KEY = {r["code"]: r["value"] for r in csv.DictReader((H/"key.tsv").open(encoding="utf-8"), delimiter="\t")}

def groups(name):
    t = "\n".join(l for l in (H/"transcription"/f"{name}.txt").read_text(encoding="utf-8").splitlines() if not l.startswith("#"))
    return re.sub(r"[A-Z]", " ", t).split()

def pairs(gs):
    out = []
    for g in gs:
        if g == "91919": continue
        g = (g + "?????")[:5]
        out += [g[:2], g[2:4]]
    return out

def dec(ps):
    return re.sub(" +", " ", "".join(KEY.get(p, f"<{p}>") for p in ps)).strip()

def collate():
    a, b, c = (groups(f"942_{x}") for x in "abc")
    a = a[:a.index("54182") + 2] + a[a.index("54182") + 3:]   # the first reception writes 18492 twice here
    assert len(a) == len(b) == len(c), (len(a), len(b), len(c))
    res = []
    for t in zip(pairs(a), pairs(b), pairs(c)):
        res.append(Counter(t).most_common(1)[0][0])
    return res

def main():
    bad = 0
    for n in ("929", "941", "942", "945"):
        ps = collate() if n == "942" else pairs(groups(n))
        text = dec(ps) + "\n"
        f = H/"decryption"/f"{n}.txt"
        if "--check" in sys.argv: bad += f.read_text(encoding="utf-8") != text
        else: f.write_text(text, encoding="utf-8", newline="\n")
        print(n, "groups", len(ps)//2, "pairs", len(ps), "with a value", sum(p in KEY for p in ps), "words", len(text.split()))
    if "--check" in sys.argv: print("check:", "FAILED" if bad else "ok"); sys.exit(bool(bad))

if __name__ == "__main__": main()
