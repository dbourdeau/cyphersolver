#!/usr/bin/env python3
"""python3 -I -B measure.py runs.tsv   (criterion: CRITERION.md)"""
import collections, random, sys

rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1], encoding='utf-8') if not l.startswith('#')]

def pairs(groups, word):
    """Longest-match alignment; one letter may be a doubled letter (rr) written with one group."""
    if len(groups) == len(word) - 1 and 'rr' in word:
        i = word.index('rr')
        word = list(word[:i]) + ['rr'] + list(word[i + 2:])
    if len(groups) != len(word):
        raise SystemExit(f'length mismatch: {groups} {word}')
    return list(zip(groups, word))

fit = collections.defaultdict(collections.Counter)
for part, run, word in rows:
    if part == 'fit':
        for g, c in pairs(run.split(), word):
            fit[g][c] += 1
key = {g: c.most_common(1)[0][0] for g, c in fit.items()}
test = [p for part, run, word in rows if part == 'test' for p in pairs(run.split(), word)]

def score(k):
    known = [(g, c) for g, c in test if g in k]
    return sum(k[g] == c for g, c in known), len(known)

ok, n = score(key)
rng = random.Random(1890)
ctl = []
for _ in range(200):
    v = list(key.values())
    rng.shuffle(v)
    ctl.append(score(dict(zip(key, v)))[0])
print(f'fit: {len(key)} groups; conflicts in fit: { {g: dict(c) for g, c in fit.items() if len(c) > 1} }')
print(f'test: {ok}/{n} = {ok / n:.3f} on known groups ({len(test)} groups in all); best of 200 permuted keys: {max(ctl)}/{n}')
for g, c in test:
    if g in key and key[g] != c:
        print(f'miss {g}: key {key[g]}, clear {c}')
full = collections.defaultdict(collections.Counter)
for part, run, word in rows:
    for g, c in pairs(run.split(), word):
        full[g][c] += 1
with open('key.tsv', 'w', encoding='utf-8') as f:
    f.write('# group\tletter\tcount\tnote; rebuilt from all of DLI.13.2492.1\n')
    for g in sorted(full):
        (c, m), = full[g].most_common(1)
        rest = {a: b for a, b in full[g].items() if a != c}
        f.write(f'{g}\t{c}\t{m}\t{"also " + str(rest) if rest else "-"}\n')
