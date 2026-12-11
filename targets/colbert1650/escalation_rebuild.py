"""Escalation step 'key-rebuild' for colbert1650 (11 Dec 2026).

For each single-word hole value (96 re/ra, 53 fi, vl u, unhooked 11 ti) put every candidate value of the sign in
its word, in its context of two words either side (the other words as the contributor's `intended` spelling), and
score the line with the shared French models. Run: python targets/colbert1650/escalation_rebuild.py
Output: ranked candidates per hole, and the per-character margin of the best over the runner-up.
Nothing here changes the key: a language model ranks spellings, it does not supply a value.
"""
import csv, os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..'))
from lang import lm

CV = os.path.join(HERE, 'cvg')
key = json.load(open(os.path.join(CV, 'key.json'), encoding='utf-8'))
VAL = {}
for sec in ('letters', 'syllables'):
    for s, d in key[sec].items():
        VAL[s] = d['value']
VAL['11'] = 'ti'
VAL['vl'] = 'u'

CAND = {'96': ['ra', 're', 'ri', 'ro', 'ru'], '53': ['fa', 'fe', 'fi', 'fo', 'fu'],
        'vl': ['a', 'e', 'i', 'o', 'u'], '11': ['ta', 'te', 'ti', 'to', 'tu', 'i', '']}  # 'i' and '' (a null): key_review.csv rejects the November attestation of an unhooked 11, and with ti the word spells larttillerie
# (document, line, group) of each hole word and the sign to vary; first value = the one the key gives
HOLES = [('0809sept', '97.20', '6', '96'), ('0809sept', '97.21', '3', '96'),
         ('12sept', '136.09', '3', '96'), ('12sept', '137.14', '1', '96'),
         ('0809sept', '97.19', '5', '53'), ('0809sept', '97.18', '1', 'vl'),
         ('12sept', '137.24', '2', '11')]

rows = {}
for d in ('0809sept', '12sept'):
    rows[d] = list(csv.DictReader(open(os.path.join(CV, d, 'words.tsv'), encoding='utf-8'), delimiter='\t'))

models = {n: lm.load(n) for n in ('fr-1600-letters', 'fr-1650-rome')}


def spell(tokens, sign, val):
    out = ''
    for t in tokens.split():
        out += val if t == sign else VAL.get(t, '?')
    return out


def run():
    res = []
    for d, line, grp, sign in HOLES:
        R = rows[d]
        i = next(k for k, r in enumerate(R) if r['line'] == line and r['groups'] == grp)
        ctx_l = ' '.join(r['intended'] for r in R[max(0, i - 2):i])
        ctx_r = ' '.join(r['intended'] for r in R[i + 1:i + 3])
        for mname, m in models.items():
            sc = []
            for c in CAND[sign]:
                w = spell(R[i]['tokens'], sign, c)
                txt = lm.norm(f'{ctx_l} {w} {ctx_r}', 'early')
                sc.append((m.per_char(txt), c, w))
            sc.sort(reverse=True)
            res.append((d, line, R[i]['intended'], sign, mname, sc))
            print(f"{d} {line} {R[i]['intended']!r} sign {sign} [{mname}]: " +
                  '  '.join(f'{c}={w}:{s:.3f}' for s, c, w in sc))
    return res


def joint96():
    """All four 96 words together: one value for all (ra/re/ri/ro), summed log-prob."""
    for mname, m in models.items():
        tot = {c: 0.0 for c in CAND['96']}
        for d, line, grp, sign in HOLES:
            if sign != '96':
                continue
            R = rows[d]
            i = next(k for k, r in enumerate(R) if r['line'] == line and r['groups'] == grp)
            ctx_l = ' '.join(r['intended'] for r in R[max(0, i - 2):i])
            ctx_r = ' '.join(r['intended'] for r in R[i + 1:i + 3])
            for c in CAND['96']:
                txt = lm.norm(f'{ctx_l} {spell(R[i]["tokens"], "96", c)} {ctx_r}', 'early')
                tot[c] += m.per_char(txt) * len(txt)
        print(f'joint 96 over the four words [{mname}] total log-prob:', {c: round(v, 1) for c, v in tot.items()})


if __name__ == '__main__':
    run()
    joint96()
