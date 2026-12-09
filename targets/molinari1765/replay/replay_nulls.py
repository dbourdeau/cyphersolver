"""Replay of Viktor Kvant's Tunis key with the 0/9 null rule, written here (his tunis_1765.py was not run).

Segmentation: the digits of a row run on; a code is three digits whose first is 1-6 (his table: [1-6][1-9][1-7] plus 698
and 255), so at each code boundary a 0 or a 9 is a null and is skipped, and the next three digits are a code. A 7 or 8
at a boundary is reported. Rows are joined in order (codes run over line ends).
Decode: his nyckel_tunis_1765.tsv, value per code; '?' for a code not in it.
Score: difflib SequenceMatcher on letters only (lower case, accents folded) between the decode and the interlinear
gloss of the same page (his D file, column klartext), as he scores it.

Run from the repository root: python targets/molinari1765/replay/replay_nulls.py [page ...]
"""
import csv, sys, difflib, unicodedata
from pathlib import Path

T = Path(__file__).resolve().parent.parent
K = T / 'contributor_kvant'
key = {r['symbol']: r['varde'] for r in csv.DictReader(open(K / 'nyckel_tunis_1765.tsv', encoding='utf-8'), delimiter='\t')}

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if c.isalpha() and not unicodedata.combining(c))

def segment(digits):
    codes, nulls, bad, i = [], 0, 0, 0
    while i < len(digits):
        d = digits[i]
        if d in '09':
            nulls += 1; i += 1; continue
        if d in '78':
            bad += 1; i += 1; continue
        if i + 3 > len(digits):
            bad += len(digits) - i; break
        codes.append(digits[i:i + 3]); i += 3
    return codes, nulls, bad

def page(name):
    rows = list(csv.DictReader(open(K / 'D' / f'R0003585_{name}.tsv', encoding='utf-8'), delimiter='\t'))
    digits = ''.join(r['siffror'].strip() for r in rows)
    gloss = ' '.join(r['klartext'].strip() for r in rows)
    codes, nulls, bad = segment(digits)
    dec = ''.join(key.get(c, '?') for c in codes)
    unk = sum(1 for c in codes if c not in key)
    sm = difflib.SequenceMatcher(None, norm(dec.replace('?', '')), norm(gloss), autojunk=False).ratio()
    return dict(page=name, digits=len(digits), codes=len(codes), nulls=nulls, bad_boundaries=bad, unvalued=unk,
                sm=round(sm, 4), decode=dec, gloss=gloss, codelist=codes)

if __name__ == '__main__':
    names = sys.argv[1:] or sorted(p.stem.replace('R0003585_', '') for p in (K / 'D').glob('*.tsv'))
    for n in names:
        r = page(n)
        print(f"{r['page']}: {r['digits']} digits, {r['codes']} codes, {r['nulls']} nulls, {r['bad_boundaries']} digits 7/8 at a boundary or left over, "
              f"{r['unvalued']} codes unvalued, SM against gloss {r['sm']}")
    if len(names) == 1:
        r = page(names[0])
        print('decode:', r['decode'])
        print('gloss: ', r['gloss'])
