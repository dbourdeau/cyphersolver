"""Check the two readings of this folder with the published SWET table and bank orders.

    python research/swet1921_caw660-1_2712/replay.py

Standard library only. For 545 and 809: frames the frozen transcription, applies the bank
order named by the indicators (targets/swet1921/pool.tsv), looks up targets/swet1921/key.tsv,
and compares with NNN-decryption.txt; then checks that the left side of every word in
NNN-division.txt spells the decryption letter for letter, and prints the share of sure words.
Also checks FREEZE.sha256.
"""
import csv, hashlib, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SW = HERE.parent.parent / "targets" / "swet1921"
KEY = {r["pair"]: r["text"] for r in csv.DictReader(open(SW / "key.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
POOL = {r["code"]: list(map(int, r["order"].split())) for r in csv.DictReader(open(SW / "pool.tsv", encoding="utf-8"), delimiter="\t")}
DEC = {x: str(i) for i, l in enumerate(open(SW / "decimal.txt", encoding="utf-8").read().splitlines()) for x in l.split()}
COUNTER = re.compile(r"00(0(25|50|75)|1(00|25|50|75)|200)$")


def groups(n):
    return [g for l in open(HERE / "frozen" / f"{n}.txt", encoding="utf-8") if not l.startswith("#") for g in l.split()]


def framed(g):
    b = [x for i, x in enumerate(g) if not (i > 20 and COUNTER.match(x))][1:]
    early, late = "".join(x[2] for x in b[:10]), b[-3] + b[-2]
    lab = lambda s: DEC.get(s[:2], "?") + DEC.get(s[2:4], "?") + s[4]
    s = "".join((x[:2] + x[3:]) if i < 10 else x for i, x in enumerate(b) if i not in (len(b) - 3, len(b) - 2))
    return s, lab(early[:5]), lab(early[5:]), lab(late[:5]), lab(late[5:])


def invert(s, order):
    w, n = len(order), len(s)
    row = [None] * n
    for p, i in enumerate(i for c in order for i in range(c, n, w)):
        row[i] = s[p]
    return "".join("·" if "?" in row[i] + row[i + 1] else KEY[row[i] + row[i + 1]] for i in range(0, n - 1, 2))


for line in open(HERE / "FREEZE.sha256", encoding="utf-8"):
    h, name = line.split()
    assert hashlib.sha256((HERE / name).read_bytes()).hexdigest() == h, name
print("FREEZE.sha256: all files match")

for n in ("545", "809"):
    s, a, c, e, b = framed(groups(n))
    assert c == e and (a == b or (n, b) == ("809", "093")), (n, a, b, c, e)  # 809: late order label reads 093 on the sheet
    text = invert(s[: int(c)], POOL[a])
    assert text == open(HERE / f"{n}-decryption.txt", encoding="utf-8").read().strip(), n
    words = open(HERE / f"{n}-division.txt", encoding="utf-8").read().split()
    left = re.sub(r"[^а-я]", "", "".join(w.split("~")[0] for w in words))
    assert left == re.sub(r"[^а-я]", "", text), n
    toks = [w for w in words if re.search("[а-я]", w)]
    bad = [w for w in toks if "~" in w]
    total = len(toks) - len(bad) + sum(len(w.split("~")[1].split("-")) for w in bad)
    print(f"{n}: order {a}, {c} digits, decryption reproduced; sure words {len(toks) - len(bad)} of {total}")
