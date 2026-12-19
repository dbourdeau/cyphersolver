"""Control for catalogue 3814: do random reciprocal keys read as Latin?
A random key pairs the letters into swaps, like the real one (8 pairs among the 20 letters of the medieval Latin alphabet,
the rest unchanged). Score = letters falling in Latin words (repository lexicon lang/lexicons/la.json.gz, words of 3+
letters, whole words only). 5000 random keys, seed 3814. Run from the repository root:
python3 targets/karlsruhe399/control.py"""
import gzip, json, random, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LEX = {w for w in json.load(gzip.open(os.path.join(ROOT, 'lang', 'lexicons', 'la.json.gz'))) if len(w) >= 3}
WORDS = "nefigigi nie tiof fiqomthm nhrmhn nifigiqugtehm dohn".split()
REAL = {'a':'h','h':'a','c':'q','q':'c','d':'t','t':'d','e':'i','i':'e','f':'s','s':'f','g':'r','r':'g','m':'n','n':'m','o':'u','u':'o'}
ALPHA = list("abcdefghiklmnopqrstu")  # 20 letters, i/j and u/v folded, no w, x kept out

def score(k):
    dec = [''.join(k.get(c, c) for c in w) for w in WORDS]
    return sum(len(w) for w in dec if w in LEX), dec

def rand_key(rng):
    a = ALPHA[:]; rng.shuffle(a); k = {}
    for i in range(8):
        x, y = a[2*i], a[2*i+1]; k[x] = y; k[y] = x
    return k

real, dec = score(REAL)
rng = random.Random(3814)
null = [score(rand_key(rng))[0] for _ in range(5000)]
n = sum(len(w) for w in WORDS)
print(f"real key: {real}/{n} letters in Latin words ({' '.join(dec)})")
print(f"5000 random reciprocal keys: mean {sum(null)/len(null):.2f}, max {max(null)}, at or above real: {sum(x >= real for x in null)}")
