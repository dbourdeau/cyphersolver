"""Control for catalogue 2558: does the key's output read as Italian/Latin because of the key, or would any key do?
Score = letters of the cipher passages covered by words of 4+ letters from the repository lexicons (Italian and Latin,
lang/lexicons/it.json.gz and la.json.gz), best non-overlapping cover of each run (dynamic programming).
Null: the same signs, the same set of values, values shuffled among the signs (2000 shuffles, seed 2558).
Run from the repository root: python3 targets/lotti1485/control.py"""
import gzip, json, os, random, re, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
LEX = set()
for lang in ('it', 'la'):
    LEX |= {w.lower().replace('v', 'u').replace('j', 'i') for w in json.load(gzip.open(os.path.join(ROOT, 'lang', 'lexicons', lang + '.json.gz'))) if len(w) >= 4}
MAXW = 14
spec = importlib.util.spec_from_file_location('rp', os.path.join(HERE, 'replay.py')); rp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rp)
RUNS = [[u for u, v in w] for lab, ws in rp.mechanical() for w in ws if w[0][0] is not None]
KEY = rp._key()
VALUED = sorted(s for s, v in KEY.items() if v)

def cover(s):
    best = [0] * (len(s) + 1)
    for i in range(1, len(s) + 1):
        best[i] = best[i - 1]
        for L in range(4, min(MAXW, i) + 1):
            if s[i - L:i] in LEX:
                best[i] = max(best[i], best[i - L] + L)
    return best[-1]

def score(k):
    tot = n = 0
    for run in RUNS:
        s = ''.join((k.get(u) or '#') for u in run).replace('v', 'u')
        tot += cover(s); n += len(s)
    return tot, n

real, n = score(KEY)
rng = random.Random(2558); vals = [KEY[s] for s in VALUED]; null = []
for _ in range(2000):
    rng.shuffle(vals); null.append(score(dict(zip(VALUED, vals)))[0])
print(f"real key: {real}/{n} letters covered by Italian/Latin words of 4+ letters")
print(f"2000 shuffled keys: mean {sum(null)/len(null):.1f}, max {max(null)}, at or above real: {sum(x >= real for x in null)}")
