#!/usr/bin/env python3
"""Replay of the third step on letter E: glossed occurrences of the five unattested signs, and the passage printed in 1885."""
import contextlib, importlib.util, io, os, re, sys, unicodedata
H = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
s = importlib.util.spec_from_file_location('occ', os.path.join(H, 'occ.py')); occ = importlib.util.module_from_spec(s); s.loader.exec_module(occ)
J = lambda *p: os.path.join(H, *p); b = io.StringIO()
with contextlib.redirect_stdout(b):
    occ.run('5APR', J('L2-A5-02-07.txt'), J('..', 'mesure-K2c', 'T-0405-plain-epoque-HOLDOUT.txt'))
    occ.run('8MAY', J('L2-M8-31-32.txt'), J('CLAIR-M8-33-34.txt'))
    occ.run('16APR', J('L2-A16-15-18.txt'), J('CLAIR-A16-19-21.txt'))
print(b.getvalue(), end=''); same = b.getvalue() == open(J('RELEVE-OCC.txt'), encoding='utf-8').read()
print('identical to RELEVE-OCC.txt:', same)
rows = [l.split('\t') for l in b.getvalue().splitlines() if not l.startswith('##')]
for g in ('5', '8xo', '8xu', 'pu', 'ul'):
    c = [sum(r[0] == g and r[2] == v for r in rows) for v in ('FOR', 'AGAINST', 'unreadable')]
    print('%-4s for %d, against %d, unreadable %d -> %s' % (g, *c, 'two occurrences: see the rule' if c[0] >= 2 else 'NOT attested'))
print('letter E unchanged: 850 sure of 897 = %.2f %% (95 %% needs 853)' % (85000 / 897))
def words(t): return ''.join(c if c.isalpha() else ' ' if not unicodedata.combining(c) else '' for c in unicodedata.normalize('NFD', t.lower())).split()
fold = lambda w: w.replace('v', 'b').replace('u', 'b').replace('y', 'i').replace('j', 'i').replace('h', '')
e = words(re.sub(r'(?m)^#.*$', '', open(J('TEXT-E2.txt'), encoding='utf-8').read()))
for l in open(J('CODOIN84-p470.txt'), encoding='utf-8'):
    if l.startswith('#') or '\t' not in l: continue
    n, q = l.split('\t'); q = words(q)
    i = max(range(len(e) - len(q) + 1), key=lambda k: sum(fold(x) == fold(y) for x, y in zip(e[k:], q)))
    d = [(x, y) for x, y in zip(e[i:], q) if fold(x) != fold(y)]
    print('CODOIN 84 p. 470, %s: %d of %d words the same; letter E / print differ:' % (n, len(q) - len(d), len(q)), d)
sys.exit(not same)
