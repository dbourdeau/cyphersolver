"""Round 37 (10 Dec 2026, issue #1589 close-out item N7): test the context-only values of Viktor Kvant's 1/12 Sep 1741
dispatch (provenance 'context_only' in r31_2026-12-09/key_hopken_1741_provenance.tsv), and the three groups with no value
(1075, 1473, 1303), against every gloss this folder holds:
  (1) his own transcription of the glossed leaves R0003636 images 8 and 134-136 (r31_2026-12-09/glossed_part1/2.tsv):
      is the group on a glossed line at all, and where;
  (2) key_1741.tsv (from the 1740 glosses and Lit. A's gloss) and key_1742.tsv (adds the Khan's letter gloss);
  (3) the gloss pairings of Lit. A (pairs_lita_1741.tsv), and 1083 from the glossed continuation of Lit. A (EXTRA).
Verdicts: 'confirmed' (a gloss gives the same value), 'refuted' (a gloss gives another value), 'unseen' (no gloss holds
the group). Writes test_context_values.tsv next to this script.
Run from the repository root:  python -I targets/hopken1740/kvant_1741sep/r37_2026-12-10/test_context_values.py"""
import csv, re, pathlib
H = pathlib.Path('targets/hopken1740')
R = H / 'kvant_1741sep/r31_2026-12-09'
prov = list(csv.DictReader(open(R / 'key_hopken_1741_provenance.tsv', encoding='utf8'), delimiter='\t'))
ctx = {r['code']: r['value'] for r in prov if r['provenance'] == 'context_only'}
for g in ('1075', '1473', '1303'):
    ctx.setdefault(g, '')
def key(p):
    k = {}
    for l in open(p, encoding='utf8'):
        if l.startswith('#'): continue
        f = l.rstrip('\n').split('\t')
        if len(f) >= 5: k[f[0]] = (f[1], f[4], f[5] if len(f) > 5 else '')
    return k
k41, k42 = key(H / 'key_1741.tsv'), key(H / 'key_1742.tsv')
gl = {}
for part in ('glossed_part1.tsv', 'glossed_part2.tsv'):
    for r in csv.DictReader(open(R / part, encoding='utf8'), delimiter='\t'):
        for t in r['tokens'].split():
            gl.setdefault(t, []).append('%s %s' % (r['page'].replace('R0003636_', ''), r['line_id']))
lita = {}
# 1083 = fle is read from the glossed continuation of Lit. A (R0003635 image 149 right), where it stands at two places
# (this folder's NOTES, reply continuation of 16 Nov 2026); that page has no pairing file, so it is entered here by hand.
EXTRA = {'1083': ('Lit. A continuation gloss, R0003635 149R', 'fle', 'two places')}
for l in open(H / 'pairs_lita_1741.tsv', encoding='utf8'):
    if l.startswith('#'): continue
    f = l.rstrip('\n').split('\t')
    if len(f) >= 4: lita.setdefault(f[1], set()).add(f[3])
def norm(s): return s.lower().replace('w', 'v').replace('å', 'a').replace('ä', 'a').replace('ö', 'o')
rows = []
for g in sorted(ctx, key=int):
    v = ctx[g]; ev = []
    if g in k41: ev.append(('key_1741', k41[g][0], k41[g][1]))
    elif g in k42: ev.append(('key_1742', k42[g][0], k42[g][1]))
    if g in lita: ev.append(('Lit. A gloss', '/'.join(sorted(lita[g])), 'pairing'))
    if g in EXTRA: ev.append(EXTRA[g])
    if not ev: verdict = 'unseen'
    elif not v: verdict = 'value from gloss: ' + ev[0][1]
    elif any(norm(e[1]) == norm(v) for e in ev): verdict = 'confirmed'
    elif any(norm(v) in norm(e[1]) or norm(e[1]) in norm(v) for e in ev): verdict = 'confirmed (cut differs)'
    else: verdict = 'refuted'
    rows.append((g, v or '(none)', '; '.join(gl.get(g, [])) or 'not on his glossed lines',
                 '; '.join('%s %s (%s)' % e for e in ev) or '-', verdict))
with open(pathlib.Path(__file__).resolve().parent / 'test_context_values.tsv', 'w', encoding='utf8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['group', 'his context value', 'on his glossed leaves 8, 134-136', 'other glosses in this folder', 'verdict'])
    w.writerows(rows)
from collections import Counter
print('groups tested', len(rows), dict(Counter(r[4].split(':')[0] for r in rows)))
for r in rows: print('\t'.join(r))
# 10 Dec 2026: two verdicts were then edited by hand in the .tsv: 1903 (French gloss Perse = Swedish Persien: confirmed) and
# the refutations that rest on a key value seen once (marked 'against a single-witness key value'); 1055 (gua gives
# 'guarantie', the period spelling: confirmed in substance).
