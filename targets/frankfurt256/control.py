"""Control for catalogue 3700: how many of the possible keys make the notes read as Hebrew?
Every sequence of 6 rows of the f. 54v table (11**6 = 1,771,561 keys, the real one included) is applied to the four
cipher words that can be checked (block1 word 1; block2's three words; block4 is the same as block2). Score = how many
of the four decode to a word in the 50,000 commonest Hebrew words (wordfreq, `pip install wordfreq`).
Run: python3 control.py"""
import itertools
from wordfreq import top_n_list
LEX = set(top_n_list("he", 50000))
H1, H2 = list("אבגדהוזחטיכ"), list("למנסעפצקרשת")
FOLD = {"ך": "כ", "ם": "מ", "ן": "נ", "ף": "פ", "ץ": "צ"}
NOTES = [["צשלחס"], ["עחרק", "זרשז", "נלצפאר"]]   # block1 word 1; block2 (= block4)

def dec(words, shifts):
    out, i = [], 0
    for w in words:
        d = ""
        for c in w:
            c = FOLD.get(c, c); s = shifts[i % 6]; i += 1
            d += H2[(H1.index(c) + s) % 11] if c in H1 else H1[(H2.index(c) - s) % 11]
        out.append(d)
    return out

REAL = (0, 4, 9, 3, 5, 7)   # rows of א ל י ע ז ר
counts = [0] * 5
real = None
for sh in itertools.product(range(11), repeat=6):
    sc = sum(w in LEX for n in NOTES for w in dec(n, sh))
    counts[sc] += 1
    if sh == REAL:
        real = (sc, [dec(n, sh) for n in NOTES])
print(f"real key אליעזר: {real[0]}/4 words in the list {real[1]}")
print("keys by number of listed words (0..4):", counts)
