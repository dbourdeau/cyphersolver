"""Check words.tsv against the key, write transcription.txt and decryption.txt, and print the counts.

words.tsv: one row per enciphered word. signs = letter value of each sign by its shape (key.tsv);
gloss = the small letters written under the signs in the book ("=" on n130-n161: not taken down separately); word = the intended word.
Usage: python build.py            (PYTHONUTF8=1 on Windows)
"""
import csv, collections, os, sys
sys.stdout.reconfigure(encoding="utf-8")
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(H, f), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
KEY = {r["letter"] for r in rd("key.tsv")}
R = rd("words.tsv")
FOLD = str.maketrans({"پ": "ب", "چ": "ج", "ژ": "ز", "گ": "ک", "ك": "ک", "ي": "ی", "ى": "ی", "ئ": "ی", "آ": "ا",
                      "أ": "ا", "إ": "ا", "ة": "ه", "ۀ": "ه", "ؤ": "و"})
def norm(w):
    return "".join(c for c in w.translate(FOLD) if c in KEY)
def lev(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d = d, [i]
        for j, y in enumerate(b, 1):
            d.append(min(p[j] + 1, d[-1] + 1, p[j - 1] + (x != y)))
    return d[-1]
signs = [s for r in R for s in r["signs"].split()]
bad = sorted({s for s in signs if s not in KEY and s != "?"})
print("rows", len(R), " signs", len(signs), " unreadable signs", signs.count("?"), " not a key letter", bad)
cls = collections.Counter(r["part"] for r in R); print("parts", dict(cls))
W = [r for r in R if r["part"] == "word"]
g = collections.Counter(r["grade"] for r in W)
ns = sum(len(r["signs"].split()) for r in W)
rs = sum(len(r["signs"].split()) for r in W if r["grade"] in "HM")
print(f"words {len(W)}: {dict(g)}; H+M {g['H']+g['M']} = {(g['H']+g['M'])/len(W):.1%}; H {g['H']/len(W):.1%}")
print(f"signs in words {ns}; in H+M words {rs} = {rs/ns:.1%}")
ex = sum(1 for r in W if r["grade"] in "HM" and "".join(r["signs"].split()) == norm(r["word"]))
rd_ = [r for r in W if r["grade"] in "HM"]
d = sum(lev("".join(r["signs"].split()), norm(r["word"])) for r in rd_)
print(f"read words spelled exactly by the key {ex} of {len(rd_)} = {ex/len(rd_):.1%}; letters off {d} of {sum(len(norm(r['word'])) for r in rd_)}")
# key against the small letters under the signs; pages 130-161 left out (their gloss column was not taken down separately)
ok = tot = 0; conf = collections.Counter(); seen = collections.Counter()
for r in R:
    a, b = r["signs"].split(), r["gloss"].split()
    if int(r["page"]) >= 130 or len(a) != len(b): continue
    for x, y in zip(a, b):
        y = norm(y)
        if len(y) != 1 or x == "?": continue
        tot += 1; seen[x] += 1; ok += x == y
        if x != y: conf[(x, y)] += 1
print(f"key against gloss, n1-n129: {ok} of {tot} = {ok/max(tot,1):.1%}; letters checked {len(seen)} of {len(KEY)}; differences {conf.most_common(20)}")
print("letters used", len(set(signs) & KEY), "unused", sorted(KEY - set(signs)))
if "--write" in sys.argv:
    # one line per page; words in the order of the page; corrections in the margin stay in words.tsv only
    import itertools
    HEAD = {"transcription.txt": "# The letter each sign stands for by its shape; ? = not legible; / between words",
            "decryption.txt": "# The enciphered words as meant; * = differs in some letter from the signs, see words.tsv; [...] = not read or doubtful",
            "translation.txt": "# The same words in English; [...] = not read or doubtful"}
    for f in HEAD:
        with open(os.path.join(H, f), "w", encoding="utf-8", newline="\n") as o:
            o.write(HEAD[f] + "\n")
            for p, g_ in itertools.groupby(W, key=lambda r: r["page"]):
                out = []
                for r in g_:
                    hole = r["grade"] in "LX"
                    exact = "".join(r["signs"].split()) == norm(r["word"])
                    out.append(r["signs"] if f == "transcription.txt" else
                               "[...]" if hole else r["sense"] if f == "translation.txt" else r["word"] + ("" if exact else "*"))
                o.write(f"n{p}: " + " / ".join(out) + "\n")
            if f == "transcription.txt":
                o.write("# Lines that give no words, not counted\n")
                for r in R:
                    if r["part"] == "added":
                        o.write(f"n{r['page']}: {r['signs']}\n")
