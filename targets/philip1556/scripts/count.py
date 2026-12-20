"""Strict count of the philip1556 reading (README Conventions: only sure words count as read).
Usage (from the target folder): python3 scripts/count.py
Checks that alignment.tsv covers transcription.txt sign for sign, then counts each word:
  key   : read if the key values of its signs (key_G.tsv, first value only) spell the word, else a hole;
  lobo  : read if every sign has a key value (no '?'), the word being given by Lobo Cabrera's printed text, else a hole;
          the script also reports how many of these the key alone (first values) or with its stated alternatives spells;
  unresolved: a hole (one word, extent unknown); null: not counted. A row whose word holds a space (a code for two words) counts as that many words."""
import itertools, sys, unicodedata
sys.path.insert(0, 'scripts')
from decrypt import load_key

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if c.isalpha() and not unicodedata.combining(c))

key = load_key('key_G.tsv')
trans = {}
for l in open('transcription.txt', encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    f = l.split(); trans[f[0]] = f[1:]
rows = [l.rstrip('\n').split('\t') for l in open('alignment.tsv', encoding='utf-8') if not l.startswith('#') and not l.startswith('line\t') and l.strip()]
# coverage
flat = [g for k in sorted(trans) for g in trans[k]]
aligned = [g for r in rows for g in r[1].split()]
assert flat == aligned, 'alignment does not cover the transcription sign for sign'
tot = holes = 0; outk = [0, 0]; inl = [0, 0]; lobo_key = lobo_alt = 0; hole_list = []
for line, signs, word, basis in rows:
    if basis == 'null':
        continue
    n = 1 if basis == 'unresolved' else len(word.split())
    tot += n
    vals = [key[g] for g in signs.split()]
    if basis == 'unresolved':
        ok = False
    elif basis == 'key':
        ok = all(v not in ('?', 'NULL') for v, a in vals) and norm(''.join(v for v, a in vals)) == norm(word)
    else:
        ok = all(v != '?' for v, a in vals) and '[' not in word  # a letter in [ ] is supplied (not in the cipher as seen): a hole
        opts = [[v] + [x for x in a.split(',') if x] for v, a in vals if v != 'NULL']
        if ok and norm(''.join(v for v, a in vals if v != 'NULL')) == norm(word):
            lobo_key += n
        if ok and any(norm(''.join(c)) == norm(word) for c in itertools.product(*opts)):
            lobo_alt += n
    bucket = inl if basis == 'lobo' else outk
    bucket[0] += n
    if ok:
        bucket[1] += n
    else:
        holes += n; hole_list.append(f'{line} {word}')
print(f'cipher words {tot}, read {tot-holes}, holes {holes}, read share {(tot-holes)/tot:.3f}')
print(f'outside Lobo Cabrera\'s passage: {outk[1]} of {outk[0]} ({outk[1]/outk[0]:.3f}); inside: {inl[1]} of {inl[0]}')
print(f'inside the passage, the key alone spells {lobo_key} of {inl[0]} words; with its stated alternatives {lobo_alt}')
print('holes:', '; '.join(hole_list))
