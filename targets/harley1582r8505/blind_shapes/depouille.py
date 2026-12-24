#!/usr/bin/env python3
"""Dépouillement du test aveugle harley1582r8505. Usage : python3 -I depouille.py [REPONSES.tsv]
Lit CORRIGE.tsv et les réponses ; n'écrit rien. Règles : PROTOCOLE.md."""
import csv, os, sys
from collections import Counter, defaultdict
D = os.path.dirname(os.path.abspath(__file__))
SEUIL, N_MIN, N_COTE = 0.95, 8, 2
TOTAL, IMPRIME, EXCLUS, OBJECTIF = 663, 630, 3, 630

def lire(p):
    with open(p, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))

def main():
    p = sys.argv[1] if len(sys.argv) > 1 else os.path.join(D, 'aveugle', 'REPONSES.tsv')
    cor = lire(os.path.join(D, 'CORRIGE.tsv'))
    perm = {r['id']: r['lettres_permises'].split() for r in lire(os.path.join(D, 'aveugle', 'A_LIRE.tsv'))}
    lignes = lire(p); err = []; rep = {}
    for r in lignes:
        i, a = (r.get('id') or '').strip(), (r.get('reponse') or '').strip().upper()
        if i not in perm: err.append(f'identifiant inconnu : {i!r}'); continue
        if i in rep: err.append(f'réponse en double : {i}')
        if a != 'ILLISIBLE' and a not in perm[i]: err.append(f'{i} : réponse non permise {a!r}')
        rep[i] = a
    err += [f'réponse absente : {i}' for i in perm if i not in rep]
    if err:
        print('ARRÊT, fichier de réponses non conforme :'); print('\n'.join(err[:40])); sys.exit(2)
    # contrôles, par classe
    ct = defaultdict(lambda: [0, 0, 0]); conf = Counter()
    for r in cor:
        if r['type'] != 'controle': continue
        c = ct[r['famille'], r['classe_attendue']]; a = rep[r['id']]
        c[0] += 1; c[1] += a == r['lettre_attendue']; c[2] += a == 'ILLISIBLE'
        if a != r['lettre_attendue']: conf[r['famille'], r['classe_attendue'], a] += 1
    n = sum(c[0] for c in ct.values()); ok = sum(c[1] for c in ct.values())
    print(f'Contrôles : {ok}/{n} exacts ({ok/n:.3f}), {sum(c[2] for c in ct.values())} illisibles')
    for k, v in sorted(conf.items()): print('  écart :', *k, 'x', v)
    # paires
    P = {}
    for r in cor:
        if r['type'] == 'controle': continue
        k = (r['famille'],) + tuple(sorted((r['classe_attendue'], r['classe_concurrente'])))
        if k in P: continue
        a, b = ct[k[0], k[1]], ct[k[0], k[2]]; m = a[0] + b[0]; x = a[1] + b[1]
        P[k] = (x, m, a[0], b[0], m >= N_MIN and min(a[0], b[0]) >= N_COTE and x / m >= SEUIL)
    print('\nPaires (exacts/total, effectifs, verdict)')
    for k, v in sorted(P.items()): print(f'  {k[0]:4}{k[1]+" / "+k[2]:12} {v[0]}/{v[1]}  ({v[2]}+{v[3]})  {"passe" if v[4] else "ÉCHOUE"}')
    # mots
    M = defaultdict(list)
    for r in cor:
        if r['type'] != 'controle': M[r['type'], r['ligne'], r['mot']].append(r)
    res = defaultdict(list); aveu = [0, 0, 0]
    for g, S in M.items():
        et = []
        for r in S:
            a = rep[r['id']]; k = (r['famille'],) + tuple(sorted((r['classe_attendue'], r['classe_concurrente'])))
            e = 'illisible' if a == 'ILLISIBLE' else 'contre' if a != r['lettre_attendue'] else 'gagne' if P[k][4] else 'paire'
            aveu[0 if e in ('gagne', 'paire') else 1 if e == 'contre' else 2] += 1
            et.append((e, r, a))
        v = next(x for x in ('contre', 'illisible', 'paire', 'gagne') if any(e[0] == x for e in et))
        res[g[0], v].append((g, et))
    print(f'\nSignes testés : {aveu[0]} dans le sens attendu, {aveu[1]} contre, {aveu[2]} illisibles')
    T = {'gagne': 'gagnés', 'contre': 'retirés (signe lu contre)', 'illisible': 'non gagnés (illisible)', 'paire': 'non gagnés (paire sans contrôle suffisant)'}
    for t, nom in (('cible', 'Mots en cause'), ('marge', 'Mots de marge (trous actuels)')):
        print('\n' + nom)
        for v in T:
            L = res[t, v]; print(f'  {T[v]} : {len(L)}')
            if v != 'gagne' or t == 'marge':
                for g, et in L: print('     ', g[1], g[2], ';', ', '.join(f"{r['id']} {r['classe_attendue']}->{a}" for e, r, a in et if e != 'gagne' or t == 'marge'))
    nc = sum(len(L) for (t, v), L in res.items() if t == 'cible')
    w, s = len(res['cible', 'gagne']), len(res['marge', 'gagne'])
    base = IMPRIME - EXCLUS - nc; fin = base + w + s
    print(f'\nBase hors mots en cause : {IMPRIME} - {EXCLUS} exclus - {nc} testés = {base}')
    print(f'Total : {base} + {w} + {s} de marge = {fin}/{TOTAL} = {100*fin/TOTAL:.2f} %')
    print('Seuil de 95 % (630/663) :', 'ATTEINT' if fin >= OBJECTIF else f'NON ATTEINT, il manque {OBJECTIF-fin} mot(s)')
main()
