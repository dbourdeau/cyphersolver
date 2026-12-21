"""DESCRIPTIF POST HOC (sans effet sur le verdict) — pièce K, page 33d, 2e tentative.
Usage : python3 -I -B variantes.py GEL_DIR KEY.tsv CLAIR.txt LECT_A.txt LECT_B.txt
Importe mesure_I.py (gelé, non modifié) depuis GEL_DIR ; n'écrit aucun fichier (sortie standard).
Variantes : (b1) tous les BS retirés ; (b2) BS = séparateurs (dans une chaîne de lettres sans espaces,
un séparateur ne produit aucune lettre : b2 est donc calculé exactement comme b1, on le vérifie) ;
(v2) deuxième lecture des variantes {a|b} ; témoins : mêmes graines et même nombre que l'outil.
"""
import random
import re
import sys
from collections import Counter

sys.path.insert(0, sys.argv[1])
import mesure_I as M  # noqa: E402

keyp, plainp, pa, pb = sys.argv[2:6]
table = M.load_key(keyp)
plain = M.normalise_plain(plainp)


def witnesses(codes, dec):
    rng = random.Random(M.SEED_TABLES)
    keys = sorted(table); vals = [table[k] for k in keys]; wt = []
    for _ in range(M.N_WITNESS):
        v = vals[:]; rng.shuffle(v)
        wt.append(M.sim(M.decode(codes, dict(zip(keys, v))), plain))
    rng2 = random.Random(M.SEED_SHUFFLE); ws = []
    for _ in range(M.N_WITNESS):
        l = list(dec); rng2.shuffle(l); ws.append(M.sim(''.join(l), plain))
    return max(wt), max(ws)


def report(name, codes):
    dec = M.decode(codes, table)
    s = M.sim(dec, plain)
    wt, ws = witnesses(codes, dec)
    w = max(wt, ws)
    print(f'  {name}: signes={len(codes)} car={len(dec)} S={s:.4f} max_tables={wt:.4f} '
          f'max_melange={ws:.4f} meilleur={w:.4f} (S>=0,65 et S>=W+0,30 : '
          f'{"oui" if s >= 0.65 and s >= w + 0.30 else "non"} — POST HOC, sans valeur de verdict)')
    return dec


def read_second_variant(path):
    codes = []
    for line in open(path, encoding='utf-8').read().splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        _, body = line.split(':', 1)
        for tok in M.TOKEN.findall(body):
            parts = tok[1:-1].split('|', 1)[1].split() if tok.startswith('{') else [tok]
            for p in parts:
                c = p.replace('?', '')
                if c == '=' or re.fullmatch(r'\(\d+\)', c) or c == '':
                    continue
                codes.append(M.JOKER if c in ('XX', '##', 'HP', '-') else c)
    return codes


def lines(p):
    out = []
    for line in open(p, encoding='utf-8').read().splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        lab, body = line.split(':', 1)
        toks = []
        for tok in M.TOKEN.findall(body):
            parts = tok[1:-1].split('|', 1)[0].split() if tok.startswith('{') else [tok]
            for p_ in parts:
                c = p_.replace('?', '')
                if c == '=' or c == '' or re.fullmatch(r'\(\d+\)', c):
                    continue
                toks.append('·' if c in ('XX', '##', 'HP', '-') else c)
        out.append((lab.strip(), toks))
    return out


def align(x, y):
    n, m = len(x), len(y)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1): D[i][0] = i
    for j in range(m + 1): D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i-1][j-1] + (x[i-1] != y[j-1]), D[i-1][j] + 1, D[i][j-1] + 1)
    i, j, p = n, m, []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i][j] == D[i-1][j-1] + (x[i-1] != y[j-1]):
            p.append((x[i-1], y[j-1])); i -= 1; j -= 1
        elif i > 0 and D[i][j] == D[i-1][j] + 1:
            p.append((x[i-1], None)); i -= 1
        else:
            p.append((None, y[j-1])); j -= 1
    return p[::-1]


print('# DESCRIPTIF POST HOC, sans effet sur le verdict (calculé après RESULTAT-brut-A/B.txt)')
for lab, path in (('A', pa), ('B', pb)):
    codes, variants = M.read_codes(path)
    print(f'\n## Lecteur {lab}')
    report('officiel (rappel, règle de l\'avenant)', codes)
    tv = dict(table); tv['HO'] = 'v'
    print(f'  (a) HO = v : S={M.sim(M.decode(codes, tv), plain):.4f}')
    nbs = codes.count('BS')
    d1 = report(f'(b1) tous les BS retirés ({nbs} BS)', [c for c in codes if c != 'BS'])
    # (b2) BS comme séparateurs : on coupe la suite aux BS puis on recolle sans séparateur
    segs, cur = [], []
    for c in codes:
        if c == 'BS':
            segs.append(cur); cur = []
        else:
            cur.append(c)
    segs.append(cur)
    d2 = ''.join(M.decode(s, table) for s in segs)
    print(f'  (b2) BS = séparateurs : chaîne identique à (b1) : {d2 == d1} ; S={M.sim(d2, plain):.4f}')
    print(f'  (d) jokers : {sum(1 for c in codes if c == M.JOKER)} ; codes inconnus : '
          f'{sorted({c for c in codes if c != M.JOKER and c not in table})}')
    print(f'  variantes {{a|b}} : {variants}')
    if variants:
        report('(v2) seconde lecture des variantes', read_second_variant(path))
    print('  fréquences des codes : ' + ', '.join(f'{k}:{v}' for k, v in Counter(codes).most_common()))

print('\n## (c) Accord A/B code à code, ligne par ligne (alignement global par ligne)')
LA, LB = lines(pa), lines(pb)
tm = ts = tg = 0
sub = Counter()
for (la, ta), (lb, tb) in zip(LA, LB):
    p = align(ta, tb)
    mt = sum(1 for x, y in p if x and y and x == y)
    st = sum(1 for x, y in p if x and y and x != y)
    g = sum(1 for x, y in p if not (x and y))
    tm += mt; ts += st; tg += g
    for x, y in p:
        if x and y and x != y: sub[(x, y)] += 1
    print(f'{la}/{lb}: A={len(ta)} B={len(tb)} accord={mt} subst={st} indels={g} taux={mt/max(len(ta), len(tb)):.2f}')
print(f'TOTAL accord={tm} subst={ts} indels={tg} ; accord/positions alignées={tm/(tm+ts+tg):.3f}')
print('(e) Substitutions A->B : ' + ', '.join(f'{x}->{y}:{c}' for (x, y), c in sub.most_common()))
print('\n## (e) Déchiffré par ligne, A puis B (règle officielle)')
for (la, ta), (lb, tb) in zip(LA, LB):
    print(f'{la} A {M.decode(ta, table)}')
    print(f'{lb} B {M.decode(tb, table)}')

# ---- ajouts K3 (post hoc) : (c) portion du clair alignée ; (e) substitutions décodage -> clair aligné
print('\n## (c) Portion du clair alignée (officiel, règle de l\'avenant) ; page 33d : 0-498 sur 1349')
for lab, path in (('A', pa), ('B', pb)):
    codes, _ = M.read_codes(path)
    dec = M.decode(codes, table)
    d, j0, j1, path_ = M.semiglobal_dp(dec, plain)
    print(f'  Lecteur {lab}: début={j0} fin={j1} sur {len(plain)} ; suite directe de 33d (fin 498) : {j0 == 499}')
    print(f'    clair aligné (début) : {plain[j0:j0+60]} ... (fin) {plain[j1-60:j1]}')
    print(f'    clair juste après : {plain[j1:j1+40]}')
    # (e) tableau décodé -> clair aligné (par caractère)
    owner = []
    for c in codes:
        v = M.JOKER if c == M.JOKER else table.get(c, M.JOKER)
        owner += [c if c != M.JOKER else 'JOKER'] * len(v)
    tab = Counter(); ok = Counter()
    for ip, jt in path_:
        if ip is None: continue
        e = plain[jt] if jt is not None else '∅'
        if dec[ip] == e: ok[owner[ip]] += 1
        else: tab[(owner[ip], dec[ip], e)] += 1
    print(f'  (e) Lecteur {lab} : substitutions (code, lettre décodée -> lettre du clair) : nombre')
    for (c, a, e), n in tab.most_common():
        print(f'    {c:6s} {a} -> {e} : {n}')
    print(f'    total substitutions/omissions={sum(tab.values())}, caractères concordants={sum(ok.values())}')
