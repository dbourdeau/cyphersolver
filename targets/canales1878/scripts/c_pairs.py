"""Key evidence: which values of key.tsv the words of key_evidence_pairs.tsv confirm.  Usage: python scripts/c_pairs.py
Only words that agree letter for letter ("exact") are counted. K0 = the 46 values of the first pair (p. 5-6 / p. 7)."""
import sys, pathlib, unicodedata
from collections import Counter
T = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(T / 'scripts'))
from c_dec import loadkey
def plain(w):
    w = unicodedata.normalize('NFD', w.lower().replace('ñ', '\1'))
    return ''.join(c for c in w if 'a' <= c <= 'z' or c == '\1').replace('\1', 'ñ')
key, k0, seen, per, slips, bad = loadkey(str(T / 'key.tsv')), loadkey(str(T / 'key_K0_pair.tsv')), Counter(), {}, 0, 0
for l in (T / 'key_evidence_pairs.tsv').read_text(encoding='utf-8').splitlines():
    if l.startswith('#') or l.startswith('cipher_page'): continue
    cp, pp, w, g, dec, st, note = l.split('\t')
    per.setdefault(f'p. {pp} for p. {cp}', Counter())[st] += 1
    got = ''.join(key.get(x, '#') for x in g.split())
    if got != dec or (st == 'exact' and got != plain(w)): bad += 1; print('mismatch', cp, w, got)
    if st == 'exact': seen.update(g.split())
for p, c in per.items(): print(f'{p}: ' + ', '.join(f'{n} {s}' for s, n in c.items()) + f' (of {sum(c.values())} words)')
num = lambda s: ' '.join(sorted(s, key=int))
print(f'{len(seen)} of {len(key)} values occur in exact words, {sum(seen.values())} groups')
print('of these, not in K0:', num([x for x in seen if x not in k0]))
print('in neither K0 nor these words:', num([x for x in key if x not in seen and x not in k0]))
print('in K0, not in these words:', num([x for x in k0 if x not in seen]))
sys.exit(1 if bad else 0)
