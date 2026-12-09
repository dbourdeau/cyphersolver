"""Arbitrage des 2 passes (PASSE-A/B) -> ARBITRAGE-v5.tsv + cle/v5/chiffre/*.tsv (format v5 : jetons a/~a, tau/~tau, c/~c, h/~h, hbar).
Règle : marque et corps retenus seulement si A et B concordent ; sinon on GARDE le label v2 (doute listé). Optionnel : REPONSES planche 5 (cle/v5/REPONSES-P5.tsv id marque) l'emporte.
usage : python3 tools/v5_arbitre.py"""
import csv, glob, os, re, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V5 = ROOT + '/cle/v5'
L = lambda f: {r['id']: r for r in csv.DictReader(open(f), delimiter='\t')}
A, B, T = L(V5 + '/PASSE-A.tsv'), L(V5 + '/PASSE-B.tsv'), L(V5 + '/TOKENS-v5.tsv')
over = {}
if os.path.exists(V5 + '/REPONSES-P5.tsv'):
    for r in csv.reader(open(V5 + '/REPONSES-P5.tsv'), delimiter='\t'):
        if len(r) >= 2 and not r[0].startswith('#'): over[r[0]] = r[1]
new = {}; out = open(V5 + '/ARBITRAGE-v5.tsv', 'w'); out.write('id\tpage\trangee\tidx\tlabel_v2\tA\tB\tdecision\tlabel_v5\tstatut\n')
S = collections.Counter()
for i, t in T.items():
    a, b = A[i], B[i]; ma, mb = a['marque'].strip(), b['marque'].strip()
    base = t['label_v2'].lstrip('~'); fam = t['famille']
    if i in over: m, st = over[i], 'planche5'
    elif ma == mb and ma in ('nu', 'barre'): m, st = ma, 'accord'
    elif ma == mb == 'autre' and fam in ('h', 'hbar'): m, st = 'nu', 'accord-autre'
    else: m, st = None, 'doute'
    # corps : on ne change que si A et B concordent pour h/hbar ; sinon label v2
    ca, cb = a['corps'].strip(), b['corps'].strip()
    body = fam
    if fam in ('h', 'hbar') and ca == cb and ca in ('h', 'hbar'): body = ca
    if m is None: lab = t['label_v2']
    elif body in ('h', 'hbar'): lab = body if m == 'nu' or body == 'hbar' else '~h'
    else: lab = ('~' if m == 'barre' else '') + body
    S[st] += 1
    new[(t['page'], t['rangee'], int(t['idx']))] = lab
    out.write('\t'.join([i, t['page'], t['rangee'], t['idx'], t['label_v2'], ma, mb, m or '?', lab, st]) + '\n')
print(dict(S), 'changés vs v2 :', sum(1 for i, t in T.items() if new[(t['page'], t['rangee'], int(t['idx']))] != t['label_v2']))
for f in glob.glob(ROOT + '/cle/v2/chiffre/CHIFFRE-*.tsv'):
    rows = list(csv.reader(open(f), delimiter='\t')); w = csv.writer(open(V5 + '/chiffre/' + os.path.basename(f), 'w'), delimiter='\t', lineterminator='\n')
    for r in rows:
        if r and r[0] != 'page':
            k = (r[0], r[1], r[2]); k = (r[0], r[1], r[2])
            for kk in [(r[0], r[1], int(r[2]))]:
                if kk in new: r[5] = new[kk]
        w.writerow(r)
