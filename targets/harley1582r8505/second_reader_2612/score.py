"""Scores answers.txt. Usage: score.py [words.tsv of the first check]"""
import csv, os, sys
from collections import Counter, defaultdict
here = os.path.dirname(os.path.abspath(__file__)); P = lambda f: os.path.join(here, f)
shape = {r['class']: r['shape'] for r in csv.DictReader(open(P('shapes.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE)}
ans = {}
for l in open(P('answers.txt')):
    t = l.split()
    for i, a in enumerate(t[1:]): ans[int(t[0]) + i] = a
key = list(csv.DictReader(open(P('answer_key.tsv')), delimiter='\t', quoting=csv.QUOTE_NONE)); assert len(key) == len(ans) == 255
ctl = [(r['name'], ans[int(r['n'])], r['n']) for r in key if r['kind'] == 'control']
# addendum: names missing from the table
for new in {a for _, a, _ in ctl if a not in shape.values() and not a.endswith('?')}:
    cl = {c for c, a, _ in ctl if a == new}; n = sum(a == new for _, a, _ in ctl)
    ok = len(cl) == 1 and n >= 2 and all(a == new for c, a, _ in ctl if c in cl)
    print('new name', new, 'classes', cl, 'controls', n, 'tied' if ok else 'not tied')
    if ok: shape[cl.pop()] = new
good = [shape[c] == a for c, a, _ in ctl]
print('controls %d/%d = %.3f, sheet %s' % (sum(good), len(good), sum(good) / len(good), 'valid' if sum(good) >= .95 * len(good) else 'NOT valid'))
for (c, a, n), g in zip(ctl, good):
    if not g: print('  missed control', n, 'class', c, 'shape', shape[c], 'answered', a)
tot = Counter(shape[c] for c, a, _ in ctl); bad = Counter(shape[c] for (c, a, _), g in zip(ctl, good) if not g); false = Counter(a.rstrip('?') for (c, a, _), g in zip(ctl, good) if not g)
usable = {s for s in tot if tot[s] >= 2 and not bad[s] and false[s] <= 1}
print('usable shapes', len(usable), 'of', len(tot), '; not usable:', ', '.join(sorted(set(tot) - usable)))
if len(sys.argv) > 1:
    exp = {}
    for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE): exp[(r['line'], r['word'].lower())] = r['signs_seen'].split()
    line = {'quils': '1.1', 'canes': '1.11', 'barbets': '1.12', 'plusieurs': '4.8', 'navarre': '4.9', 'principaute': '4.11', 'esloigner': '2.17', 'desquels': '2.24', 'belieure': '3.10', 'defie': '3.26', 'armee': '3.27', "n'y": '3.27', 'bagues': '3.44', 'sauoir': '3.48'}
    W = defaultdict(dict)
    for r in key:
        if r['kind'] == 'target': W[r['name']][int(r['i'])] = ans[int(r['n'])]
    for w, l in line.items():
        e = exp.get((l, w)) or exp.get((l, {'navarre': 'nauarre'}.get(w, w))); g = [W[w][i] for i in sorted(W[w])]
        if w == "n'y": print(w, 'expected', e, [shape.get(x, x) for x in e], 'read', g); continue
        st = ['ok' if shape.get(x, x) == a and a in usable else 'NO' for x, a in zip(e, g)]
        print(w, 'signs', len(e), len(g), 'WORD CONFIRMED' if len(e) == len(g) and set(st) == {'ok'} else 'word not confirmed', [(x, a) for x, a, s in zip(e, g, st) if s == 'NO'])
