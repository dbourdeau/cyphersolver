"""Control for catalogue 4203: how much of the key output segments into Spanish words, with the real key and with
2000 random keys (the same 18 letters given to the 18 groups in random order, seed 1).

Coverage = share of decoded letters covered by words of 3+ letters from the repository's Spanish lexicon
(lang/lexicons/es.json.gz), best segmentation, unread groups (??) skipped. Run from the repository root or from this
folder."""
import gzip, json, os, random
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
LEX = set(w for w in json.load(gzip.open(os.path.join(ROOT, 'lang', 'lexicons', 'es.json.gz'), 'rt')) if len(w) >= 3)
MAXW = 12
rows = open(os.path.join(HERE, 'key.tsv')).read().split('\n')[1:]
K = dict(r.split('\t') for r in rows if r)
runs = [l.strip().split(': ')[1].split('.') for l in open(os.path.join(HERE, 'transcription.txt')) if l.startswith('run')]


def coverage(key):
    tot = cov = 0
    for run in runs:
        for seg in ''.join(key.get(g, ' ') for g in run).split():
            n = len(seg); best = [0] * (n + 1)
            for i in range(1, n + 1):
                best[i] = best[i - 1]
                for j in range(max(0, i - MAXW), i - 2):
                    if seg[j:i] in LEX: best[i] = max(best[i], best[j] + i - j)
            tot += n; cov += best[n]
    return cov / tot


real = coverage(K)
rng = random.Random(1); syms = list(K); vals = list(K.values()); sc = []
for _ in range(2000):
    rng.shuffle(vals); sc.append(coverage(dict(zip(syms, vals))))
print(f"real key: {real:.3f} of decoded letters in Spanish words; 2000 random keys: mean {sum(sc)/len(sc):.3f}, "
      f"max {max(sc):.3f}, >= real: {sum(s >= real for s in sc)}")
