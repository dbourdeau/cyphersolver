"""Recount of marburg1635 with the period decipherment (rule: REGLE.txt). Python 3, no arguments.
Reads the two word tables of the folder; writes words.tsv, control.tsv and result.txt beside this file."""
import random, re, sys
from pathlib import Path
here = Path(__file__).resolve().parent
target = Path(sys.argv[1]) if len(sys.argv) > 1 else here.parents[1]

def table(path, col):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        f = line.split("\t")
        if f[0].isdigit():
            rows.append((int(f[0]), f[1], f[col].strip()))
    return rows

A = table(target / "r4536/reading_l01-07_strict.txt", 4)
B = table(target / "texts/R4500_l08-14_strict.txt", 3)
words = [("1-7",) + r for r in A] + [("8-14",) + r for r in B]
assert (len(A), len(B)) == (44, 47)

# The decipherer's letters over R4536, word by word (gloss_R1.txt / gloss_R2.txt): struck letters left out, his letters above
# the line taken in. Only entries that are not the same as the word read by the key are spelled out here, with the remark.
G = {
 ("1-7",14): ("diese[e]", "last sign under a blot; the e may belong to the next word"),
 ("1-7",15): ("[e]rts", "o read as a blotted e or a dot"),
 ("1-7",16): ("halbedr", "null d not struck; same word"),
 ("1-7",17): ("[r]as", "first letter struck (r or x), t struck; the gloss of R4500 has 'observiren' here"),
 ("1-7",18): ("begrir", "f f not made out; the gloss of R4500 has 'observiren' here"),
 ("1-7",19): ("endägegen", "same word; the 'en' before it ends begriffen"),
 ("1-7",28): ("wa[b]", "b for s"),
 ("1-7",32): ("mantenirung", "h struck, no u written"),
 ("1-7",34): ("keisere", "e at the hook; same word, abbreviated in the cipher"),
 ("1-7",43): ("conjunctur[a]", "last letter blotted"),
 ("1-7",26): ("nnicht", "stray n; same word"),
 ("8-14",7): ("[di]enatur", "t, r, t struck; not made out"),
 ("8-14",10): ("s[a]", "vowel blotted"),
 ("8-14",14): ("keisere", "e at the hook; same word, abbreviated in the cipher"),
 ("8-14",18): ("ihredr", "null d not struck; same word"),
 ("8-14",19): ("chur", "last r struck, no f written"),
 ("8-14",24): ("n[a]chmals", "vowel blotted (a R1, o? R2)"),
 ("8-14",25): ("alledrunderthenigst", "null d not struck; same word"),
 ("8-14",37): ("er", "r for s (R1 notes that it could be s)"),
 ("8-14",45): ("nnicht", "stray n; same word"),
}
SAME = {("1-7",16),("1-7",19),("1-7",34),("1-7",26),("8-14",14),("8-14",18),("8-14",25),("8-14",45)}

# Holes: what the key gives, what the decipherer has, decision, tests that fail, reason
H = {
 ("1-7",2): ("landts[W:]and / landtstaud", "Landts Hand", "hole", "B", "the decipherer has 'Landts Hand', not a word for this place"),
 ("1-7",6): ("seit", "zeit", "read", "", "z written over his s, both readers; one letter"),
 ("1-7",8): ("dcshall / dcshal", "schall", "hole, apart", "C E", "'schall' written above, both readers, and Schall is a word; but the word after it is not filled, the d before it is left over, and the gloss of R4500 has other words here"),
 ("1-7",9): ("uer", "der", "hole, apart", "C E", "'der' written above, both readers; it stands between two words that are not filled, and the gloss of R4500 has other words here"),
 ("1-7",10): ("rur brachten / ihr uracsten", "uber brachten", "hole, apart", "C D E", "'uber' written above, both readers; more than one letter away from the signs, R4500 has other signs, and its gloss has other words here"),
 ("1-7",13): ("krn / lgu", "kan", "read", "", "a written above, both readers; one letter of R4536; the gloss of R4500 has 'kann' too"),
 ("1-7",25): ("zuhahl", "zuh|mahl", "read", "", "on R4536 the h stays before 'mahl'; the gloss of R4500 has 'zumahl' whole, between solte and nicht; one letter"),
 ("1-7",30): ("dossen", "döß en", "hole", "B", "slip copied from the cipher"),
 ("8-14",3): ("nichan", "nichan", "hole", "B", "slip copied from the cipher"),
 ("8-14",12): ("allerhocstg'", "alledrhoecstge", "hole", "B", "slip copied from the cipher (no h)"),
 ("8-14",15): ("maiesten", "Maiestet", "read", "", "t written above his n, both readers; one letter"),
 ("8-14",22): ("uaiern", "uaieren", "hole", "B", "slip copied from the cipher (u for b)"),
 ("8-14",33): ("afl", "fal", "read", "", "'fal' written above, both readers; two neighbours exchanged; Fall in the spelling of the time"),
}
holes = [(p, n) for p, n, w, s in words if s == "H"]
assert set(holes) == set(H) and len(holes) == 13

out = ["lines\tn\tword\tkey alone\tdecipherment\tcount with decipherment\tfails\tremark"]
for p, n, w, s in words:
    k = (p, n)
    if s == "H":
        key, g, dec, fails, why = H[k]
        out.append("\t".join([p, str(n), w, "hole (%s)" % key, g, dec, fails, why]))
    else:
        g, why = G.get(k, ("same letters", ""))
        out.append("\t".join([p, str(n), w, "read", g, "read", "", why]))
(here / "words.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")

readw = [(p, n, w) for p, n, w, s in words if s == "R"]
assert len(readw) == 78
def agrees(k): return k not in G or k in SAME
sample = random.Random(20261230).sample(readw, 20)
c = ["lines\tn\tword read by the key\tdecipherment\tagrees\tremark"]
for p, n, w in sample:
    g, why = G.get((p, n), ("same letters", ""))
    c.append("\t".join([p, str(n), w, g, "yes" if agrees((p, n)) else "no", why]))
(here / "control.tsv").write_text("\n".join(c) + "\n", encoding="utf-8")

def cnt(part, ok):
    ks = [(p, n, s) for p, n, w, s in words if part in (p, "all")]
    r = sum(1 for p, n, s in ks if s == "R" or (s == "H" and H[(p, n)][2] in ok))
    return "%d of %d (%.1f%%)" % (r, len(ks), 100 * r / len(ks))
R = ["text\tkey alone\tkey or decipherment\tif schall, der, uberbrachten also count"]
for part, lab in (("1-7", "lines 1-7"), ("8-14", "lines 8-14"), ("all", "whole")):
    R.append("\t".join([lab, cnt(part, ()), cnt(part, ("read",)), cnt(part, ("read", "hole, apart"))]))
R.append("control: %d of 20 agree" % sum(agrees((p, n)) for p, n, w in sample))
R.append("all words read by the key: %d of 78 agree" % sum(agrees((p, n)) for p, n, w in readw))
(here / "result.txt").write_text("\n".join(R) + "\n", encoding="utf-8")
print("\n".join(R))
