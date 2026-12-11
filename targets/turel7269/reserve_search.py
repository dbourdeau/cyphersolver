"""Uniqueness test for catalogue 7269 (Clement -> Aimee Turel card).
Simulated annealing over injective maps of the 10 cipher signs (0-6,8,9,R) to a-z,
scored by a French character 4-gram model (with word boundaries) trained on Hugo,
Les Miserables I-II (Project Gutenberg, local copies). Reports the frozen key's score,
distinct local optima, and per-sign alternatives. Use --help for input files and search options."""
import sys, math, random, re, unicodedata, json
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent
INV = HERE / 'transcription.tsv'
# Supply local UTF-8 copies of Project Gutenberg books 17489 and 17493.
import argparse
args = argparse.ArgumentParser()
args.add_argument('corpus', type=Path, nargs=2)
args.add_argument('--mode', default='reserve', choices=('all','fit','reserve'))
args.add_argument('--restarts', type=int, default=200)
options = args.parse_args()
CORP = options.corpus
SIGNS = list('012345689R')
TRUE = dict(zip(SIGNS, 'snitupecar'))
mode = options.mode

def strip(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
text = ' '.join(strip(p.read_text(encoding='utf-8', errors='ignore')).lower() for p in CORP)
words = re.findall(r'[a-z]+', text)
wc = Counter(words)
q = Counter();
for w in words:
    s = ' ' + w + ' '
    for i in range(len(s) - 3): q[s[i:i+4]] += 1
tot = sum(q.values()); floor = math.log10(0.01 / tot)
qlog = {k: math.log10(v / tot) for k, v in q.items()}

rows = [l.split('\t') for l in INV.read_text().splitlines()]
groups = {'fit': ['fit'], 'reserve': ['reserve', 'margin'], 'all': ['fit', 'reserve', 'margin']}[mode]
toks = []
for g, l in rows:
    if g not in groups: continue
    for w in l.split():
        if '?' in w: continue
        toks.append(''.join(c if c == 'R' else c.lower() for c in w))

def dec(k): return [''.join(k.get(c, c) for c in w) for w in toks]
def score(k):
    s = 0.0
    for w in dec(k):
        w = ' ' + w + ' '
        for i in range(len(w) - 3): s += qlog.get(w[i:i+4], floor)
    return s
def hits(k): return sum(1 for w in dec(k) if wc.get(w, 0) >= 2)

letters = 'abcdefghijklmnopqrstuvwxyz'
def anneal(rng, iters=12000, T0=4.0):
    vals = rng.sample(letters, 10); k = dict(zip(SIGNS, vals)); s = score(k)
    best = (s, dict(k))
    for it in range(iters):
        T = T0 * (1 - it / iters) + 0.05
        k2 = dict(k); a = rng.choice(SIGNS)
        if rng.random() < 0.5:
            b = rng.choice(SIGNS); k2[a], k2[b] = k2[b], k2[a]
        else:
            used = set(k2.values()); k2[a] = rng.choice([x for x in letters if x not in used])
        s2 = score(k2)
        if s2 >= s or rng.random() < math.exp((s2 - s) / T):
            k, s = k2, s2
            if s > best[0]: best = (s, dict(k))
    return best

rng = random.Random(7269)
R = options.restarts
res = {}
for r in range(R):
    s, k = anneal(rng)
    key = ''.join(k[c] for c in SIGNS)
    if key not in res or res[key] < s: res[key] = s
ts = score(TRUE)
out = {'mode': mode, 'tokens': len(toks), 'restarts': R, 'true_key': ''.join(TRUE[c] for c in SIGNS),
       'true_score': round(ts, 2), 'true_hits': hits(TRUE),
       'found_true_in_restarts': ''.join(TRUE[c] for c in SIGNS) in res,
       'distinct_optima': len(res),
       'top10': [(k, round(s, 2), hits(dict(zip(SIGNS, k))), ' '.join(dec(dict(zip(SIGNS, k)))[:12])) for k, s in sorted(res.items(), key=lambda x: -x[1])[:10]]}
# per-sign single changes from the frozen key
sens = {}
for c in SIGNS:
    alts = []
    for x in letters:
        if x == TRUE[c]: continue
        k = dict(TRUE)
        other = [d for d in SIGNS if k[d] == x]
        if other: k[other[0]] = TRUE[c]
        k[c] = x; alts.append((round(score(k) - ts, 2), x, hits(k)))
    alts.sort(reverse=True); sens[c] = alts[:2]
out['single_sign_best_alternatives(delta_logp, letter, hits)'] = sens
print(json.dumps(out, indent=1, ensure_ascii=False))
