# Étape 4a (mesure-E) : étendue de la pièce E calculée sur les NOMBRES seuls (inputs/*_P135_nombres_sans_gloses.txt).
# python3 -I -B bornes_E_sans_gloses.py -> sortie/bornes_E_sans_gloses.txt
# Aucune glose de E n'est chargée (fichiers sans glose produits par sed, cf. LOG.md).
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib
INP = os.path.join(HERE, 'inputs')
tab = {int(k): tuple(v) for k, v in json.load(open(os.path.join(HERE, 'sortie', 'table_v2.json')))['table'].items()}
G = {r: lib.parse(os.path.join(INP, f'lecteur{r}_P135_nombres_sans_gloses.txt'), with_gloss=False) for r in 'AB'}
out = ['# Étendue de E (P135) sur les nombres seuls, table v2 ; borne SUPÉRIEURE de la portion (tous les groupes, glosés ou non)']
res = {}
for r, o in (('A', 'B'), ('B', 'A')):
    n = sum(len(g['toks']) for g in G[r]); net = sum(1 for g in G[r] for x in g['nums'] if x is not None)
    known = sum(1 for g in G[r] for x in g['nums'] if x in tab and tab[x][0] != '')
    nul = sum(1 for g in G[r] for x in g['nums'] if x in tab and tab[x][0] == '')
    conf = lib.confirmed_groups(G[r], G[o]); kc = sum(1 for g in conf for x in g['nums'] if x in tab and tab[x][0] != '')
    res[r] = dict(groupes=len(G[r]), nombres=n, nets=net, connus=known, nuls=nul, groupes_confirmes=len(conf), connus_confirmes=kc)
    out.append(f'lecteur {r} : {len(G[r])} groupes, {n} nombres, {net} nets, {known} connus non nuls (couverture {known/n:.3f}), {nul} nuls prédits ; '
               f'groupes confirmés par {o} (règle D, pour mémoire) {len(conf)}, connus {kc}')
    out.append('  par groupe (nombre:valeur ; ? inconnu, ∅ nul, × douteux) : ')
    for g in G[r]:
        out.append(f'   g{g["g"]:<3d} ' + ' '.join(f'{t}:' + ('×' if x is None else ((tab[x][0] or '∅') if x in tab else '?'))
                                            for t, x in zip(g['toks'], g['nums'])))
json.dump(res, open(os.path.join(HERE, 'sortie', 'bornes_E_sans_gloses.json'), 'w'), indent=1)
open(os.path.join(HERE, 'sortie', 'bornes_E_sans_gloses.txt'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
