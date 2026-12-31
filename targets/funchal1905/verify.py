"""funchal1905: check the rebuilt code book and the additives.

python verify.py
1. every decoded group, minus its telegram's additive (0 in 1905; 11200 Feb-Mar 1906; 14100 later 1906), gives a base group;
   the base groups sorted by number should give their words in alphabetical order (a one-part code). Breaks are listed.
2. repeated words: a word decoded under two additives must give the same base group.
"""
import csv, unicodedata, collections, pathlib
here = pathlib.Path(__file__).parent
def nm(s):
    s = unicodedata.normalize('NFD', s.lower()); return ''.join(c for c in s if unicodedata.category(c) != 'Mn' and c.isalpha())
rows = [r for r in csv.reader(open(here / 'decryption.txt', encoding='utf-8'), delimiter='\t') if r and not r[0].startswith('#')]
dec = [(int(r[3]), r[4], r[0], int(r[1]), r[2]) for r in rows if r[5] == 'clerk']
base = collections.defaultdict(set)
for b, w, pg, g, s in dec: base[b].add(w)
ks = sorted(k for k in base if k < 24500)          # 24xxx-26xxx: place names, kept apart
ok = brk = 0
for a, b in zip(ks, ks[1:]):
    wa, wb = sorted(base[a])[0], sorted(base[b])[0]
    if nm(wa) <= nm(wb): ok += 1
    else: brk += 1; print(f'order break: {a:05d} {wa}  >  {b:05d} {wb}')
print(f'{len(dec)} decoded groups, {len(base)} base groups; {ok} of {ok+brk} neighbouring pairs in alphabetical order')
byword = collections.defaultdict(set)
for b, w, pg, g, s in dec: byword[w].add((b, s))
for w, v in sorted(byword.items()):
    adds = {s for b, s in v}
    if len(adds) > 1: print(f'{w}: ' + ', '.join(f'{b:05d} ({s})' for b, s in sorted(v)) + ('  SAME base' if len({b for b, s in v}) == 1 else '  DIFFERENT'))
