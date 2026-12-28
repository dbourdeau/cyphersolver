#!/usr/bin/env python3
"""python3 -I -B measure.py KEY.tsv runs.tsv
Criterion (fixed before the run): the unchanged rosas1927 key must give at least 0.90 of the letters of the glossed
runs, and beat 200 keys with the same values permuted. An unglossed run counts as read only if the output is a
Spanish word as it stands, with nothing corrected. '?' = sign not readable, counted as wrong.
Not blind: the reader saw the glosses and had applied the key by eye before writing this."""
import difflib, random, sys

key = {}
for l in open(sys.argv[1], encoding='utf-8'):
    if not l.startswith('#') and l.strip():
        f = l.rstrip('\n').split('\t')
        key[f[0]] = f[1]
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[2], encoding='utf-8') if not l.startswith('#')]

def dec(run, k):
    return ''.join(k.get(c.lower(), '?') for c in run if c != '-')

def score(k):
    ok = n = 0
    for run, gloss in rows:
        if gloss != '-':
            ok += sum(b.size for b in difflib.SequenceMatcher(None, dec(run, k), gloss, autojunk=False).get_matching_blocks())
            n += len(gloss)
    return ok, n

for run, gloss in rows:
    print(f'{run}\t{dec(run, key)}\t{gloss}')
ok, n = score(key)
rng = random.Random(1928)
ctl = []
for _ in range(200):
    v = list(key.values())
    rng.shuffle(v)
    ctl.append(score(dict(zip(key, v)))[0])
print(f'glossed letters: {ok}/{n} = {ok / n:.3f}; best of 200 permuted keys: {max(ctl)}/{n}')
