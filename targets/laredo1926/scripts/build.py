"""Decode the enciphered words of this target with its letter-pair key and count them.

Reads words.tsv (item, line, cipher as written, doubtful letters, intended word, gloss, note) and key.tsv;
writes texts/decryption.tsv and prints the counts. A word counts as exact when the key turns the letters on
the sheet into the intended word (accents and case ignored, abbreviation points dropped).
Run from the target folder: python scripts/build.py
"""
import csv, re, sys, unicodedata
from pathlib import Path

here = Path(__file__).resolve().parent.parent
pairs = {}
skip = {}
for line in (here / 'key.tsv').read_text(encoding='utf-8').splitlines():
    if not line or line.startswith('#') or line.startswith('cipher'):
        continue
    c, p, note = (line.split('\t') + [''])[:3]
    pairs[c.upper()] = p.upper()
    if 'not in ' in note:
        skip.setdefault(c.upper(), set()).update(re.findall(r'not in (\S+)', note))


def plain(s):
    s = unicodedata.normalize('NFD', s)
    return ''.join(ch for ch in s if unicodedata.category(ch) != 'Mn').upper()


def decode(c, item=''):
    c = re.sub(r'\[([A-Za-z])/[A-Za-z]\]', r'\1', c)   # a doubtful letter: take the first reading
    out = ''
    for ch in c.upper():
        if not ch.isalpha():
            out += '' if ch in '.-' else ch
        elif ch in pairs and item not in skip.get(ch, ()):
            out += pairs[ch]
        else:
            out += ch
    return out


rows = list(csv.DictReader((here / 'words.tsv').open(encoding='utf-8'), delimiter='\t'))
out = []
per = {}
for r in rows:
    d = decode(r['cipher'], r['item'])
    want = re.sub(r'[^A-Z ]', '', plain(r['intended']))
    exact = want != '' and d.replace(' ', '') == want.replace(' ', '')
    out.append({**r, 'decode': d, 'exact': 'yes' if exact else 'no'})
    k = per.setdefault(r['item'], [0, 0])
    k[0] += 1
    k[1] += exact
(here / 'texts').mkdir(exist_ok=True)
with (here / 'texts' / 'decryption.tsv').open('w', encoding='utf-8', newline='\n') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()), delimiter='\t', lineterminator='\n')
    w.writeheader()
    w.writerows(out)
tot = [sum(v[0] for v in per.values()), sum(v[1] for v in per.values())]
for k, v in per.items():
    print(f'{k}: {v[1]} of {v[0]} cipher words exact')
print(f'total: {tot[1]} of {tot[0]} exact ({tot[1] / tot[0]:.1%})')
