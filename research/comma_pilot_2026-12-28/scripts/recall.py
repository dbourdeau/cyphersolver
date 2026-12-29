"""Recall on real manuscript lines put into each cipher, with extra random letter errors, and false alarms on the same lines in clear.
usage: python -X utf8 recall.py parts.jsonl vocab_dir n_docs weight_threshold ..."""
import sys, os, json, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core
path, vd, nd, *th = sys.argv[1:]; th = [float(t) for t in th]; H = int(os.environ.get('HIGHDF', '40'))
NAMES, DEC, REAL = core.systems(); df = np.load(os.path.join(vd, 'df.npy'), mmap_mode='r'); lp = np.load(os.path.join(vd, 'lp.npy'))
random.seed(1); rng = np.random.default_rng(1)
docs = [l.split('\t') for l in open(os.path.join(vd, 'docs.tsv'), encoding='utf8')]
docs = [d for d in docs if d[5].startswith('Massively') and int(d[7]) > 300 and int(d[1]) < 4e6]
L = []
with open(path, 'rb') as f:
    for d in random.sample(docs, min(int(nd), len(docs))):
        f.seek(int(d[0])); t = json.loads(f.readline())['text'].split('\n')
        L += [l for l in random.sample(t, min(60, len(t))) if 20 <= len(l) <= 70]
print(len(L), 'lines'); base = core.enc('\n'.join(L) + '\n')
out = np.zeros((2000000, 10), np.int64)
for words in ('whole line', 'three words'):
    for noise in (0, .1, .25):
        print('==', words, 'extra letter errors', noise, '| share of lines found at weight >=', th)
        for k in range(REAL):
            E = np.arange(26, dtype=np.uint8)
            vow = NAMES[k].startswith('vowel')
            for c in range(1, 24):
                p = DEC[k][c]
                if p != c: E[p] = c          # plain letter -> cipher letter
            x = E[base]
            if words != 'whole line':        # keep only a run of three words in cipher, the rest of the line in clear
                x = base.copy(); s = 0
                for e in np.flatnonzero(base == core.NL):
                    w = [i for i in range(s, e) if base[i] and (i == s or not base[i - 1])]
                    if len(w) > 3:
                        q = random.randrange(len(w) - 3); x[w[q]:w[q + 3]] = E[base[w[q]:w[q + 3]]]
                    s = e + 1
            if noise:
                m = (x > 0) & (x < 24) & (rng.random(len(x)) < noise); x[m] = rng.integers(1, 24, m.sum())
            n = min(core.scan(x, df, lp, DEC[k:k + 1], 2, H, out, len(out)), len(out)); o = out[:n]
            print('  %-14s' % NAMES[k], ' '.join('%.2f' % (np.unique(o[(o[:, 9] >= t * 1000) & (o[:, 7] > 0), 0]).size / len(L)) for t in th),
                  '| letter model alone, gain > .45: %.2f' % ((o[:, 7] > 450).sum() / len(L)))
