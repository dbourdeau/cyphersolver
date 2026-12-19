"""Control for fol. 28r: does a random key read the page as well as key.json?
Reference = the reading of reading_f28r.md (lower case, umlauts as written, holes dropped).
The signs of transcription_f28r_pass2.txt get a random permutation of the same letter values (5000 keys, seed 2836);
a word counts when its decode equals the reading word, allowing b/p for B and u/v for O.
Run: python3 control_f28r.py"""
import random
from decode_f28r_pass2 import KEY, lines

READING = ("der freye mensch aus meiner republick die natur hat ihm den schoensten pallast gebaut seine wenige "
           "kunst macht sich ihn bekuem mit einem dankbaren blick preist er seinen schoepfer geht heiter zur arbeit die mutter "
           "ist mutter kinder sind kinder kein fuerst kein senat beherscht sie die gesetze der natur sind "
           "in ihr herz gepraegt alles gehoert allen den allvater zu ehren bauten mehrere ihm seinen tempel gott loben sie "
           "aber durch ihr ganzes thun getraeumt und gezeichnet von paul malwieur wien im oct").split()
ALT = {"B": "bp", "+B": "bp", "O": "uv"}

def words():
    from pathlib import Path
    for l in (Path(__file__).resolve().parent / "transcription_f28r_pass2.txt").read_text().splitlines():
        if not l or l.startswith("#") or l.startswith("date2"):
            continue
        for w in l.split(":", 1)[1].split("|"):
            yield [t.rstrip("?") for t in w.split()]

WORDS = list(words())
assert len(WORDS) == len(READING), (len(WORDS), len(READING))

def score(k):
    hit = 0
    for toks, r in zip(WORDS, READING):
        if len(toks) == len(r) and all(c == k[t].split(" ")[0] or (k[t] == KEY[t] and c in ALT.get(t, "")) for t, c in zip(toks, r)):
            hit += 1
    return hit

signs = sorted({t for w in WORDS for t in w})
real = score(KEY)
rng = random.Random(2836)
vals = [KEY[s] for s in signs]
null = []
for _ in range(5000):
    rng.shuffle(vals)
    k = dict(KEY); k.update(zip(signs, vals))
    null.append(score(k))
print(f"28r: key.json {real}/{len(READING)} words; 5000 random keys: mean {sum(null)/len(null):.2f}, max {max(null)}, at or above real: {sum(x >= real for x in null)}")
