"""Look up one Belgian telegram (Peking 1900, George Lasry's book J) in Sittler 1879, and rerun the measure.

python check_reading.py 529 units.txt [wordlist.txt]

units.txt: the four-figure units of the telegram, in order, copied by the reader from George Lasry's message page
           (words in clear may stay in; only four-figure units are used). They are not reproduced in this folder.
wordlist.txt: any long French text of the period. The README names the one used. Without it, only the lookup is run.
"""
import hashlib, math, random, re, sys, unicodedata
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
SHA = {"529": "51980ecc0a512fba09bce487f7d18400363c086aefeb6c2c47d8ef3971f354c9",
       "551": "dc0e759d50fad523d3ee4e0c368cfc3b0fd896c7edb004712138a91a8428d356"}
# line offsets of the shifted controls, drawn once per telegram before the tables were consulted
SHIFTS = {"529": [8, 30, 31, 36, 43, 45, 73, 75], "551": [15, 17, 36, 44, 70, 76, 79, 82]}
KNOWN = {"0001", "2206", "3379", "6963"}  # George Lasry's values, left out of the score


def plain(s):
    s = unicodedata.normalize("NFD", s.lower().replace("œ", "oe"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def main():
    msg, path = sys.argv[1:3]
    units = re.findall(r"\b\d{4}\b", Path(path).read_text(encoding="utf-8"))
    same = hashlib.sha256(" ".join(units).encode()).hexdigest() == SHA[msg]
    print(len(units), "units;", "same as ours" if same else "NOT the sequence we used")
    book = {}
    for row in (HERE / "book_places.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        t, l, w = row.split("\t")
        book[int(t), int(l)] = w
    missing = set()

    def place(t, l):
        if (t, l) not in book:
            missing.add((t, l))
        return book.get((t, l), "")

    real = {u: place(int(u[:2]) + 1, int(u[2:])) for u in units}
    print(" | ".join(f"{u} {real[u] or '-'}" for u in units))
    if len(sys.argv) < 4:
        return
    words = Counter(re.findall(r"[a-z]+", plain(Path(sys.argv[3]).read_text(encoding="utf-8", errors="ignore"))))

    def score(key):
        out = []
        for u in units:
            if u not in KNOWN:
                w = re.findall(r"[a-z]+", plain(key[u]))
                out.append(sum(math.log10(words[x] + .5) for x in w) / len(w) if w else math.log10(.5))
        return sum(out) / len(out)

    wrap = lambda l: (l - 1) % 99 + 1
    types, tables = sorted(set(units)), sorted({int(u[:2]) for u in units})
    best = score(real)
    print("reading", round(best, 3))
    r = random.Random(1)
    shifted = [score({u: place(int(u[:2]) + 1, wrap(int(u[2:]) + r.choice(SHIFTS[msg]))) for u in types})
               for _ in range(100)]
    r = random.Random(2)
    moved = [score({u: place(tables[(tables.index(int(u[:2])) + r.choice((1, 2))) % len(tables)] + 1, int(u[2:]))
                    for u in types}) for _ in range(100)]
    for name, v in (("shifted lines", shifted), ("exchanged tables", moved)):
        print(name, "best", round(max(v), 3), "mean", round(sum(v) / len(v), 3),
              "at or above the reading:", sum(x >= best for x in v))
    print("places not copied:", sorted(missing))


main()
