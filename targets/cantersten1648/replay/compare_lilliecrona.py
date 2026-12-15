"""Compare Kvant's 1648 Cantersten letter table with his blind 1657 Lilliecrona key (round 26, 8 Dec 2026).

Inputs (both his files, as deposited): contributor_kvant/nyckel_1648.tsv (columns kod, em_bokstav, blind_sv17, frekvens)
and research/kvant_zenodo_2026-12-05/lilliecrona1657/resultat.json ("nyckel"). Letters folded w=v, u=v, j=i.
Also applies the 1657 key unchanged to the 1648 transcription and reports the letter ratio against the volume's gloss
on the glossed lines (crude: no block alignment, as in replay_key.py)."""
import csv, json, sys, difflib
from pathlib import Path
T = Path(__file__).resolve().parents[1]
R = T.parents[1]
fold = lambda c: {'w': 'v', 'u': 'v', 'j': 'i'}.get(c, c)
k48 = {int(r['kod']): r for r in csv.DictReader(open(T / 'contributor_kvant/nyckel_1648.tsv', encoding='utf-8'), delimiter='\t')}
k57 = {int(k): v for k, v in json.load(open(R / 'research/kvant_zenodo_2026-12-05/lilliecrona1657/resultat.json', encoding='utf-8'))['nyckel'].items()}
for col in ('em_bokstav', 'blind_sv17'):
    for lo, minf in ((4, 0), (4, 5)):
        shared = [c for c in k48 if lo <= c <= 108 and c in k57 and int(k48[c]['frekvens']) >= minf]
        same = [c for c in shared if fold(k48[c][col]) == fold(k57[c])]
        print(f'1648 {col} vs 1657 blind, codes {lo}-108, freq>={minf}: {len(same)}/{len(shared)}')
        if minf == 5:
            print('  differ:', [(c, k48[c][col], k57[c], k48[c]['frekvens']) for c in shared if c not in same])
# null: same comparison after a random relabelling of the 1657 key (100 shuffles)
import random
shared = [c for c in k48 if 4 <= c <= 108 and c in k57 and int(k48[c]['frekvens']) >= 5]
vals = [k57[c] for c in shared]
best = []
rng = random.Random(1)
for _ in range(1000):
    rng.shuffle(vals)
    best.append(sum(fold(k48[c]['em_bokstav']) == fold(v) for c, v in zip(shared, vals)))
print(f'null (1000 shuffles of the 1657 values over the same codes): max {max(best)}, mean {sum(best)/len(best):.1f}')
# the 1657 key applied unchanged to the 1648 glossed lines, beside the 1648 table, same crude ratio as replay_key.py
import glob, re
def f2(s):
    s = s.lower().replace('v', 'w').replace('j', 'i')
    return re.sub(r'[^a-zåäöw]', '', s)
def toks(s):
    return [t.strip('?~') for t in s.split() if t.strip('?~').isdigit()]
k48s = {str(c): r['em_bokstav'] for c, r in k48.items()}
k57s = {str(c): v for c, v in k57.items()}
for f in sorted(glob.glob(str(T / 'contributor_kvant/D/*.tsv'))):
    rows = [l.rstrip('\n').split('\t') for l in list(open(f, encoding='utf-8'))[1:]]
    out = {}
    for name, key in (('1648 table', k48s), ('1657 key', k57s)):
        P = G = ''
        for r in rows:
            if r[1] == 'CT':
                P += f2(''.join(key.get(t, '') for t in toks(r[2]) if int(t) <= 115))
                G += f2(r[3])
        out[name] = difflib.SequenceMatcher(None, P, G, autojunk=False).ratio()
    print('%-10s gloss ratio: 1648 table %.3f | 1657 key unchanged %.3f' % (Path(f).name, out['1648 table'], out['1657 key']))
