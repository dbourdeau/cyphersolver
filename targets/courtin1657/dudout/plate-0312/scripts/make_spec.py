# -*- coding: utf-8 -*-
"""v2 (02/12, avant toute réponse, après contrôle à l'œil des vignettes v1 jamais montrées) : boîtes E2, E3 resserrées (haut du 9 exclu), contexte S5 agrandi (7 entier). Écrit spec-v2.json ; v1 = spec.json.
Écrit spec.json de la planche courtin-0312 (Courtin → Charles X Gustave, 29 juin 1657, Riksarkivet R0003500, vues 068-070).
Boîtes relevées à la main sur les vues pleine résolution (zooms quadrillés au pas de 10 px), AVANT toute vignette."""
import json, os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IM = {v: 'courtin-1657/full/v%s.jpg' % v for v in ('068', '069', '070')}
# Atlas : formes de la MÊME main, prises hors cibles, valeur confirmée par un mot sûr (FICHE-LECTURE, « ancrages sûrs »).
F = {
 'F1': ('1', [['069', [923, 2686, 944, 2723], 'v069g.L15, 1 de « 41 » (ce)'], ['070', [1742, 1335, 1762, 1370], 'v070g.L3, 1 de « 41 » (ce)'],
              ['069', [3428, 1190, 3452, 1233], 'v069d.L7, 1 de « 41 » (ce)']]),
 'F7': ('7', [['069', [3274, 1652, 3311, 1684], 'v069d.L12, 7 de « 79- » (mo)'], ['068', [4405, 2636, 4442, 2675], 'v068d.L1, 7 de « 76- » (ma)'],
              ['070', [1398, 1928, 1442, 1968], 'v070g.L9, « 7 » (d)']]),
 'ST': ('tréma', [['069', [4362, 2875, 4392, 2888], 'v069d.L19, tréma de « 5: » (u)'], ['069', [4636, 2860, 4670, 2871], 'v069d.L19, tréma de « 44: » (que)'],
                  ['070', [1772, 1893, 1808, 1910], 'v070g.L9, tréma de « 68: » (se)']]),
 'SB': ('barre', [['070', [1663, 1911, 1721, 1924], 'v070g.L9, barre de « 9- » (s)'], ['069', [4258, 1237, 4336, 1253], 'v069d.L8, barre de « 58- » (la)'],
                  ['068', [4615, 2624, 4689, 2638], 'v068d.L1, barre de « 92- » (ne)']]),
 'SC': ('circonflexe', [['069', [920, 2254, 958, 2281], 'v069g.L11, circonflexe de « 34^ »'], ['069', [1982, 2535, 2022, 2563], 'v069g.L14, circonflexe de « 11^ » (vo)'],
                        ['070', [1228, 1134, 1257, 1156], 'v070g.L2, circonflexe de « 10^ »']]),
 'SF': ('trait de fin de ligne', [['070', [2388, 1720, 2442, 1745], 'v070g, fin du trait de remplissage d’une ligne en clair (L7)'],
                                  ['069', [2385, 1445, 2432, 1465], 'v069g, fin du trait de remplissage d’une ligne en clair (avant L5)'],
                                  ['070', [2388, 1044, 2450, 1075], 'v070g, fin du trait de remplissage d’une ligne en clair (avant L2)']]),
}
D = ['F1', 'F7']; S = ['ST', 'SB', 'SC']; E = ['SB', 'ST', 'SF']
Q = [  # code, vue, boîte, options, lecture actuelle (T-C1657) ou contrôle, lieu, contexte explicite (None = défaut)
 ('D1', '069', [1460, 1458, 1486, 1502], D, 'F1', None, 'v069g.L4, chiffre de « 1- » (T-A 1?7-, T-B 1-?7-)', [1414, 1446, 1515, 1512]),
 ('D2', '069', [1595, 1550, 1627, 1587], D, 'F7', None, 'v069g.L5, 2e chiffre de « 67: » (T-B 67:?61:)', [1545, 1518, 1675, 1597]),
 ('D3', '069', [1018, 2088, 1054, 2122], D, 'F7', None, 'v069g.L9, 1er chiffre de « 71: » (T-B 71:?11:)', None),
 ('D4', '069', [1659, 2180, 1702, 2217], D, 'F7', None, 'v069g.L10, 1er chiffre de « 71: » (T-A 71:?)', None),
 ('M1', '069', [4494, 1233, 4530, 1250], S, 'ST', None, 'v069d.L8, signe sur « 58: » du mot irrésolu (T-A 58:, T-B 58)', None),
 ('M2', '069', [4669, 1223, 4704, 1240], S, 'ST', None, 'v069d.L8, signe sur « 86 » du mot irrésolu (T-A 86, T-B 86:)', None),
 ('S1', '070', [962, 1136, 994, 1152], S, 'ST', None, 'v070g.L2, signe sur « 56: » {rupture} (T-A et T-B 56:?)', None),
 ('S2', '070', [2078, 1134, 2116, 1154], S, 'ST', None, 'v070g.L2, zone au-dessus de « 74 » {Roys} (lu sans signe ; référence d’équilibre = tréma)', [2030, 1122, 2165, 1200]),
 ('S3', '069', [3148, 1628, 3185, 1644], S, 'ST', None, 'v069d.L12, signe sur « 74: » (le ; T-A et T-B 74:*)', None),
 ('S4', '070', [1162, 1810, 1192, 1826], S, 'ST', None, 'v070g.L8, signe sur « 74: » (le ; T-A et T-B 74:*)', [1128, 1798, 1240, 1872]),
 ('S5', '070', [1487, 1896, 1517, 1922], S, 'ST', None, 'v070g.L9, signe sur le 2e « 7 » de « 7 7: » (T-A 7:?, T-B 7")', [1442, 1884, 1562, 1975]),
 ('S6', '070', [1439, 1506, 1470, 1522], S, 'ST', None, 'v070g.L5, signe sur « 58: » (T-A 58, T-B 58:)', None),
 ('S7', '070', [1468, 1602, 1497, 1619], S, 'ST', None, 'v070g.L6, signe sur « 58: » (T-A 58, T-B 58:)', None),
 ('S8', '069', [3638, 2455, 3670, 2471], S, 'ST', None, 'v069d.L18, signe sur « 8: » (T-B 8:?)', None),
 ('S9', '068', [4527, 2622, 4565, 2644], S, 'ST', None, 'v068d.L1, signe sur « 60: » (T-A 60:?, T-B 60:*)', None),
 ('E1', '069', [2372, 2338, 2423, 2358], E, 'SB', None, 'v069g.L12, trait sur « 8- » après « 97 » {ga} (T-B 8-?)', [2290, 2326, 2445, 2412]),
 ('E2', '069', [2398, 1795, 2438, 1818], E, 'SB', None, 'v069g.L7, trait sur le « 9- » final (T-A 9-?, T-B 9)', [2300, 1785, 2445, 1870]),
 ('E3', '069', [2407, 1997, 2438, 2025], E, 'SB', None, 'v069g.L9, trait sur le « 9- » final (T-A 9-?, T-B 9)', [2300, 1987, 2445, 2075]),
 ('E4', '069', [2392, 2106, 2440, 2132], E, 'SB', None, 'v069g.L10, trait sur le « 59- » final (T-A 59-?, T-B 59)', [2300, 2094, 2445, 2178]),
 ('K1', '069', [4158, 866, 4196, 881], S, None, 'ST', 'contrôle : v069d.L5, tréma de « 44: » (Duquesne)', None),
 ('K2', '069', [4699, 2869, 4758, 2880], S, None, 'SB', 'contrôle : v069d.L19, barre de « 9- » (Duquesne)', None),
 ('K3', '069', [1228, 2484, 1262, 2520], D, None, 'F7', 'contrôle : v069g.L13, 2e 7 de « 77- » (me, d’armer)', None),
]
spec = {'planche': 'courtin-0312', 'seeds': {'questions': 1657312, 'options': 1657313}, 'images': IM,
        'forms': {k: {'lecture': v[0], 'ex': v[1]} for k, v in F.items()}, 'questions': []}
for code, vue, box, opts, ref, ctrl, lieu, ctx in Q:
    if ctx is None:
        if opts is D: ctx = [box[0] - 48, box[1] - 12, box[2] + 48, box[3] + 12]
        else: ctx = [box[0] - 45, box[1] - 12, box[2] + 45, box[1] + 62]  # signe suscrit : montrer le nombre dessous
    d = {'code': code, 'cible': [vue, box], 'ctx': ctx, 'options': opts, 'lieu': lieu}
    if ctrl: d['controle'] = ctrl
    else: d['lecture_actuelle'] = ref
    spec['questions'].append(d)
json.dump(spec, open(os.path.join(OUT, 'spec-v2.json'), 'w'), ensure_ascii=False, indent=1)
print(len(spec['questions']), 'questions')
