"""Control for catalogue 563: does the key's output read as German because of the key, or would any key do?
Score = letters covered by German words of 4+ letters (repository lexicon lang/lexicons/de.json.gz, modern German,
so Early New High German spellings are often missed: the score is a floor), best non-overlapping cover of each line
(dynamic programming). Null: the same signs and the same set of values, values shuffled among the valued signs
(2000 shuffles, seed 563); only the single-letter signs are shuffled; nulls, double-letter, word and name signs keep their values.
Run from the repository root: python3 targets/eck1532/control.py"""
import gzip, json, os, random, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FOLD = str.maketrans({'ä': 'a', 'ö': 'o', 'ü': 'u', 'ß': 's', 'v': 'u', 'j': 'i', 'y': 'i'})
LEX = {w.lower().translate(FOLD) for w in json.load(gzip.open(os.path.join(ROOT, 'lang', 'lexicons', 'de.json.gz'))) if len(w) >= 4}
MAXW = 16
spec = importlib.util.spec_from_file_location('rp', os.path.join(HERE, 'replay.py')); rp = importlib.util.module_from_spec(spec); spec.loader.exec_module(rp)
LINES = [[u for w in ws for u, v in w] for lab, ws in rp.mechanical()]
KEY = rp._key()
VALUED = sorted(s for s, v in KEY.items() if v and len(v) == 1)   # letter signs; word, name and double-letter signs keep their values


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
    for line in LINES:
        s = ''.join((k.get(u) if k.get(u) is not None else '#') for u in line).lower().replace(' ', '').replace('.', '').translate(FOLD)
        tot += cover(s); n += len(s)
    return tot, n


real, n = score(KEY)
rng = random.Random(563); vals = [KEY[s] for s in VALUED]; null = []
for _ in range(2000):
    rng.shuffle(vals); null.append(score(dict(zip(VALUED, vals), **{s: KEY[s] for s in KEY if s not in VALUED}))[0])
print(f"real key: {real}/{n} letters covered by German words of 4+ letters")
print(f"2000 shuffled keys: mean {sum(null)/len(null):.1f}, max {max(null)}, at or above real: {sum(x >= real for x in null)}")
