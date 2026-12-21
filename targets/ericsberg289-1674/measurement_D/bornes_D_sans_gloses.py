# Étape 4 : borne de la portion D calculée sur les NOMBRES seuls (fichiers *_nombres_sans_gloses.txt).
# python3 -I -B bornes_D_sans_gloses.py -> sortie/bornes_D_sans_gloses.txt
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib
INP = os.path.join(HERE, 'inputs'); PAGES = ['128', '129', '130', '131', '132']
tab = {int(k): tuple(v) for k, v in json.load(open(os.path.join(HERE, 'sortie', 'table_apprise.json')))['table'].items()}
G = {r: {p: lib.parse(os.path.join(INP, f'lecteur{r}_P{p}_nombres_sans_gloses.txt'), with_gloss=False) for p in PAGES} for r in 'AB'}
out = ['# Borne portion D (nombres seuls ; groupes avec ou sans glose, la glose n\'étant pas chargée)']
for r, o in (('A', 'B'), ('B', 'A')):
    ng = nn = nk = nz = tot = totg = 0
    for p in PAGES:
        tot += sum(len(g['toks']) for g in G[r][p]); totg += len(G[r][p])
        conf = lib.confirmed_groups(G[r][p], G[o][p])
        ng += len(conf)
        for g in conf:
            nn += len(g['nums']); nk += sum(1 for n in g['nums'] if n in tab and tab[n][0] != ''); nz += sum(1 for n in g['nums'] if n in tab and tab[n][0] == '')
    out.append(f'lecteur {r} : {totg} groupes, {tot} nombres au total ; confirmés par {o} : {ng} groupes, {nn} nombres, dont {nk} connus non nuls de la table (couverture {nk/nn:.3f}), {nz} nuls')
open(os.path.join(HERE, 'sortie', 'bornes_D_sans_gloses.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
