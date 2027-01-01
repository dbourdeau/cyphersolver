#!/usr/bin/env python3
"""This cipher against targets/sosa1554/letters2-5 (AGI, INDIFERENTE,737,N.171), sign by sign. Standard library only.   python controls/sibling.py > controls/SIBLING.txt
Takes the words that stand in both texts, written with the same number of signs, and pairs their signs by position. The names of the shapes differ,
because the two copies were made apart; the question is whether each of our signs always meets the same sign of theirs."""
import collections, re, unicodedata
from pathlib import Path
H = Path(__file__).resolve().parent.parent
S = H.parent / 'sosa1554' / 'letters2-5'


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
    return re.sub(r'(.)\1+', r'\1', re.sub(r'm(?=[bp])', 'n', s.replace('v', 'u').replace('j', 'i').replace('y', 'i')))


key = dict(l.split('\t')[:2] for l in (S / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])
theirs = collections.defaultdict(collections.Counter)
for l in (S / 'transcription.txt').read_text(encoding='utf-8').splitlines():
    if l[:1] != '#' and '\t' in l:
        for w in re.sub(r'\{[^}]*\}', ' / ', l.split('\t')[1]).split('/'):
            t = w.split()
            if t and not any(x.endswith('?') or x not in key for x in t):
                theirs[norm(''.join(key[x] for x in t))][tuple(t)] += 1
pair, words, kinds, forms = collections.defaultdict(collections.Counter), 0, set(), collections.Counter()
for l in (H / 'words.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    at, word, signs, gives, cls = l.split('\t')
    t, n = signs.split(), norm(gives)
    if cls != 'sure' or n not in theirs:
        continue
    forms['words of ours that also stand in the letters'] += 1
    same = [(c, x) for x, c in theirs[n].items() if len(x) == len(t)]
    if not same:
        forms['... never written there with the same number of signs'] += 1
        continue
    words += 1
    kinds.add(n)
    for a, b in zip(t, max(same)[1]):
        pair[a][b] += 1
tot = sum(sum(c.values()) for c in pair.values())
top = sum(c.most_common(1)[0][1] for c in pair.values())
print('Written by sibling.py. Our cipher and that of targets/sosa1554/letters2-5, compared on the words that stand in both.')
for k, v in forms.items():
    print(f'{k}: {v}')
print(f'compared: {words} words ({len(kinds)} different), {tot} signs, {len(pair)} different signs of ours')
print(f'signs that meet their usual partner: {top} of {tot} ({top / tot:.1%})\n')
print('ours\ttheirs (times)\tvalue in their key')
for a in sorted(pair, key=lambda a: -sum(pair[a].values())):
    c = pair[a].most_common()
    print(f"{a}\t{', '.join(f'{b} ({n})' for b, n in c)}\t{key[c[0][0]]}")
