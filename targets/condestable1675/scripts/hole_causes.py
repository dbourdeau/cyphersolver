#!/usr/bin/env python3
"""Sorts every hole of the thirteen counted letters by its cause, from the groups scripts/judge.py gives to it:
  sign    at least one of its groups is lost, cut, or left open between shapes with different values
  code    every group is clear, but at least one has no value in the key
  part    every group is clear and has a value, and they give only the beginning or the end of the word, or nothing of it (the rest is
          past the page edge or was left out by the clerk)
  spell   every group is clear and has a value, but the values do not spell the word (slips; departures)
  python3 -I scripts/hole_causes.py KEY [--list]"""
import subprocess, sys, collections, os
H = os.path.dirname(os.path.abspath(__file__)); K = sys.argv[1]
key = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(K, encoding='utf-8') if '\t' in l and not l.startswith('#')}
def nz(w):
    w = w.lower().strip('-')
    for a, b in (('ñ', 'n'), ('v', 'u'), ('b', 'u'), ('y', 'i'), ('j', 'i'), ('z', 'c'), ('ll', 'l'), ('mp', 'np')): w = w.replace(a, b)
    return w
D = '0913 0619 0828 1120 2409n123 2409n054 2409n144 2409n156 2414n073 2414n034 2414n089 2410n040 2411f001'.split()
T = collections.Counter(); print('letter\tholes\tsign\tcode\tpart\tspell')
for d in D:
    r = subprocess.run([sys.executable, '-I', H + '/judge.py', K, f'{H}/../transcription/{d}_cipher_settled.tsv', f'{H}/../reading/{d}_reading_keyv9.md', '--list'], capture_output=True, text=True).stdout
    c = collections.Counter()
    for l in r.splitlines()[:-1]:
        f = l.split('\t')
        if len(f) < 4 or f[3] != 'hole': continue
        x = 'spell'
        for g in (f[4].split() if len(f) > 4 else []):
            if g == '/': continue
            if g == '?' or '|' in g and len({key.get(a, a + '?') for a in g.split('|')}) > 1: x = 'sign'; break
            if g not in key and '|' not in g: x = 'code'
        if x == 'spell' and f[1] == 'dep':
            v, w = nz(''.join(key.get(g.split('|')[0], '') for g in (f[4].split() if len(f) > 4 else []) if g != '/')), nz(f[2])
            if not v or v != w and (w.startswith(v) or w.endswith(v)): x = 'part'
        c[x] += 1
        if '--list' in sys.argv: print(d, x, *f, sep='\t')
    T.update(c); print(d, sum(c.values()), c['sign'], c['code'], c['part'], c['spell'], sep='\t')
print('total', sum(T.values()), T['sign'], T['code'], T['part'], T['spell'], sep='\t')
