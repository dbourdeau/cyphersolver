#!/usr/bin/env python3
"""ÍB 45 4to 348r: every table we hold against every shape choice and reading order. Prints any output containing a name crib
or an Icelandic word of 4+ letters. Run from the target folder: python3 scripts/ib45_attempt.py (about 3 minutes)"""
import itertools, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # the target folder
ROOT = os.path.dirname(os.path.dirname(HERE))
signs = []
for l in open(os.path.join(HERE, 'transcription_ib45.tsv'), encoding='utf-8'):
    if l[0] in '#p': continue
    f = l.rstrip('\n').split('\t'); signs.append([a.lower() for a in f[4].split('|')])
orders = {'rows': [0,1,2,3,4,5,6,7], 'cross_h_then_v': [4,5,6,2,7], 'cross_v': [2,5,7], 'columns': [0,1,4,2,5,7,3,6],
          'rows_rev': [7,6,5,4,3,2,1,0]}
def inv(d): return {v: k for k, v in d.items()}
tables = {}
lat = 'abcdefghiklmnopqrstuxyz'          # 23 letters
lat26 = 'abcdefghijklmnopqrstuvwxyz'
ice = 'aábdðeéfghiíjklmnoóprstuúvxyýþæö'
for name, al in (('lat23', lat), ('lat26', lat26), ('ice', ice)):
    for k in range(1, len(al)):
        tables[f'shift{k:+d}_{name}'] = {al[i]: al[(i - k) % len(al)] for i in range(len(al))}
    tables[f'atbash_{name}'] = {al[i]: al[-1 - i] for i in range(len(al))}
pairs = 'a x b d c e f z g t h k i l m n o þ p q r s u y æ ö'.split()
Y = {}
for i in range(0, len(pairs), 2): Y[pairs[i]] = pairs[i+1]; Y[pairs[i+1]] = pairs[i]
tables['yraletr_lbs4858'] = Y
ram = dict(zip('abcdefghiklmnopqrstuxyz', 'rzuatgxdeþsilhkmonyqþcs'))   # JS 149 fol. 221r plain->cipher (doubtful entries as read 27 Dec)
tables['ramvillingar_js149'] = inv(ram)
# Lbs 908 8vo 26v-27r 'Villuletur' column as read 28 Dec (plain->cipher; uncertain cells omitted)
v908 = {'c':'a','d':'b','e':'e','f':'z','g':'f','h':'k','k':'h','l':'i','m':'n','n':'m','o':'þ','p':'q','q':'p','s':'s','u':'y','y':'u','þ':'o','æ':'æ'}
tables['villuletur_lbs908'] = inv(v908)
cribs = ['styr', 'stir', 'tyr', 'þorv', 'thorv', 'torv', 'sigur', 'bjorn', 'björn', 'grim', 'herra', 'anno']
import sys; sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'docs'))
import _check_reading   # its lexicon('is'): lang/lexicons/is.json.gz if present, else built from lang/corpora/is-1830-1920.txt
lex = {w for w in _check_reading.lexicon('is') if len(w) >= 4}
if not lex: sys.exit('No Icelandic word list: first run  python -m lang.corpora is-1830-1920  from the repository root (NOTES.md).')
hits = set()
for tname, t in tables.items():
    for oname, order in orders.items():
        for choice in itertools.product(*[signs[i] for i in order]):
            pl = ''.join(t.get(c, '?') for c in choice)
            for cr in cribs:
                if cr in pl: hits.add((tname, oname, ''.join(choice), pl, 'crib ' + cr))
            for i in range(len(pl)):
                for j in range(i + 4, len(pl) + 1):
                    if pl[i:j] in lex: hits.add((tname, oname, ''.join(choice), pl, 'word ' + pl[i:j]))
print(len(tables), 'tables x', len(orders), 'orders; hits:', len(hits))
crib_hits = [h for h in hits if h[4].startswith('crib')]
print('crib hits:', len(crib_hits))
for h in sorted(crib_hits)[:40]: print('  ', h)
words = sorted({h[4] for h in hits if h[4].startswith('word')})
print('distinct 4+ letter words produced:', len(words), words[:60])
from collections import Counter
print('crib counts:', Counter(h[4] for h in crib_hits))
print('tables giving a crib:', Counter(h[0] for h in crib_hits).most_common(8))
# null: random 8-letter strings drawn with Icelandic letter frequencies, same shape-choice multiplicity, same tables/orders
import random
random.seed(1)
freq = 'aaaaaaaarrrrrrnnnnnniiiiiiissssssttttteeeeeeuuuuullllmmmkkkgggdddfffhhooovvbbbppjyyþþæö'
null_cr = 0
for trial in range(20):
    fake = [[random.choice(freq) for _ in range(len(s))] for s in signs]
    found = False
    for tname, t in tables.items():
        for oname, order in orders.items():
            for choice in itertools.product(*[fake[i] for i in order]):
                pl = ''.join(t.get(c, '?') for c in choice)
                if any(cr in pl for cr in ('styr', 'þorv', 'torv', 'sigur')): found = True; break
            if found: break
        if found: break
    null_cr += found
print('null: random sign sets giving a 4+-letter name crib (styr/þorv/torv/sigur):', null_cr, 'of 20')
