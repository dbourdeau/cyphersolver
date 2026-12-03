# -*- coding: utf-8 -*-
"""v2 (02/12, avant toute réponse, après contrôle à l'œil des vignettes v1 jamais montrées) : boîtes B1 (descendue), A8, C4 (élargies à droite), B3 (bord gauche rogné). Écrit spec-v2.json ; v1 = spec.json.
Écrit spec.json de la planche gerlach-p188-0312 (Wellcome MS.309, pp.188-207, chiffre de Gerlach, clé de Kohn key_v2).
Boîtes relevées à la main sur les scans 2000 px (rendus à composantes numérotées + zooms quadrillés), AVANT toute vignette.
Règle : ../REGLE-SELECTION.md. Exemples = formes de la MÊME main, hors cibles, valeur confirmée par un mot sûr."""
import json, os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IM = {s: 'gerlach1252/p188-207/img/scan%s.jpg' % s for s in ('0193', '0195', '0199', '0202', '0203', '0207', '0209')}
F = {
 'ARW': ('g (o lié par une barre à un crochet plat)', [['0199', [753, 722, 802, 748], 'p.194 L05, « laugen »'], ['0199', [1510, 1830, 1563, 1884], 'p.194 L18, « tragen »'],
         ['0202', [621, 1005, 670, 1040], 'p.197 L08, « geriben »']]),
 'SG': ('de (σ à queue montante + 7), main des pp.194-197', [['0202', [1072, 735, 1135, 780], 'p.197 L06, « souil der »'], ['0202', [1083, 1895, 1142, 1937], 'p.197 L18, « mit der luna »'],
        ['0202', [793, 1974, 859, 2020], 'p.197 L19, « nemlich der »']]),
 'SGQ3': ('de (σ à queue montante + 7), main des pp.202-204', [['0207', [1150, 395, 1204, 431], 'p.202 L01, « de »'], ['0207', [1064, 465, 1122, 504], 'p.202 L02, « de »'],
          ['0209', [1370, 1148, 1426, 1180], 'p.204 L10, « de di »']]),
 'SIG': ('d (σ à queue montante seul)', [['0199', [1414, 790, 1461, 824], 'p.194 L06, « und »'], ['0199', [1343, 2205, 1392, 2250], 'p.194 L22, « und »'],
         ['0202', [837, 833, 882, 878], 'p.197 L07, « und »']]),
 'G': ('g (signe en « 2e »)', [['0203', [1332, 1241, 1382, 1287], 'p.198, « coagulir »'], ['0203', [959, 1334, 1016, 1380], 'p.198, « geus »'],
       ['0193', [1553, 1466, 1593, 1508], 'p.188, table alphabétique']]),
 'HRT': ('k (cœur)', [['0199', [1291, 631, 1333, 680], 'p.194 L04, « sagck »'], ['0203', [1068, 572, 1112, 612], 'p.198, « armoniack »'],
         ['0193', [1659, 1466, 1690, 1506], 'p.188, table alphabétique']]),
 'HASH': ('m (dièse)', [['0199', [1399, 1474, 1435, 1515], 'p.194 L14, « mit »'], ['0199', [645, 1934, 687, 1986], 'p.194 L19, « im »'],
          ['0202', [439, 655, 481, 700], 'p.197 L04, « materi »']]),
 'STAR': ('m (étoile)', [['0193', [755, 398, 792, 442], 'p.188, « nemet »'], ['0203', [628, 976, 677, 1019], 'p.198, « machet »'],
          ['0195', [1210, 1385, 1242, 1422], 'p.190, « uermachet »']]),
 'H': ('n (H)', [['0199', [1448, 482, 1473, 513], 'p.194 L02, « brennet »'], ['0199', [1609, 1063, 1635, 1094], 'p.194 L09, « unten »'],
       ['0202', [735, 1430, 765, 1479], 'p.197 L13, « wen »']]),
 'QQ': ('q (Ǝ barré)', [['0202', [845, 559, 892, 612], 'p.197 L03, « quer »'], ['0202', [326, 1090, 364, 1145], 'p.197 L09, « quinta »'],
        ['0202', [616, 1614, 667, 1667], 'p.197 L15, « quinta »']]),
 'THREE': ('w (3)', [['0199', [878, 485, 906, 519], 'p.194 L02, « weis »'], ['0199', [1533, 1483, 1562, 1520], 'p.194 L14, « wein »'],
         ['0202', [671, 1430, 699, 1479], 'p.197 L13, « wen »']]),
}
DG = ['ARW', 'SG', 'SIG']; DK = ['SIG', 'HRT', 'ARW']; MN = ['HASH', 'STAR', 'H']; GQ3 = ['ARW', 'SGQ3', 'G']; QQ = ['QQ', 'THREE']
Q = [  # code, scan, boîte, options, référence (lecture actuelle) ou None, contrôle ou None, lieu
 ('A1', '0199', [1015, 546, 1071, 586], DG, 'SG', None, 'p.194 L03, signe de « o[de]r » (aveugle : ARW)'),
 ('A2', '0199', [754, 1382, 811, 1422], DG, 'SG', None, 'p.194 L13, signe de « [de]m » (aveugle : ARW)'),
 ('A3', '0199', [1279, 1561, 1328, 1592], DG, 'SG', None, 'p.194 L15, signe de « aneinan[de]r » (aveugle : ARW)'),
 ('A4', '0199', [1532, 1938, 1592, 1979], DG, 'SG', None, 'p.194 L19, signe de « fur [de]r » (aveugle : ARW)'),
 ('A6', '0199', [825, 2297, 878, 2335], DG, 'SG', None, 'p.194 L23, signe de « [?balde] » (aveugle : ARW?)'),
 ('A7', '0199', [686, 2374, 742, 2415], DG, 'SG', None, 'p.194 L24, signe de « er[d]en » (aveugle : ARW?)'),
 ('A8', '0199', [1106, 877, 1140, 927], DK, 'HRT', None, 'p.194 L07, 1er signe de « [k]olben » (aveugle : SIG?)'),
 ('A9', '0199', [725, 1132, 776, 1182], DK, 'HRT', None, 'p.194 L10, 1er signe de « [k]olben » (aveugle : SIG?)'),
 ('A10', '0199', [636, 470, 668, 518], MN, 'H', None, 'p.194 L02, 1er signe de « [N]emet » (aveugle : m)'),
 ('A11', '0199', [618, 2445, 660, 2505], MN, 'H', None, 'p.194 L25, 1er signe de « [n]och » (aveugle : m?)'),
 ('A12', '0199', [1293, 970, 1322, 1003], MN, 'HASH', None, 'p.194 L08, signe de « war[m]e » (aveugle : H)'),
 ('B1', '0209', [662, 393, 718, 434], GQ3, 'ARW', None, 'p.204 L01, 1er signe de « [G]iorni » (aveugle : SIG+SEVEN)'),
 ('B2', '0209', [1536, 730, 1585, 770], GQ3, 'ARW', None, 'p.204 L05, signe de « o[g]lio » (aveugle : SIG+SEVEN)'),
 ('B3', '0209', [1480, 815, 1528, 862], GQ3, 'ARW', None, 'p.204 L06, signe de « fle[g]ma » (aveugle : SIG+SEVEN)'),
 ('B5', '0209', [846, 2148, 896, 2200], GQ3, 'ARW', None, 'p.204 L22, signe de « ar[g]ento » (aveugle : SIG+SEVEN)'),
 ('B6', '0209', [1140, 1056, 1186, 1102], QQ, 'QQ', None, 'p.204 L09, 1er signe de « [?quaranta] » (aveugle : QQ?)'),
 ('B8', '0209', [1658, 2245, 1692, 2296], MN, 'H', None, 'p.204 L23, signe de « u[n]tzia » (aveugle : m ; ligne de réglure)'),
 ('C1', '0202', [1036, 416, 1096, 453], DG, 'SG', None, 'p.197 L01, signe de « in der ? » (aveugle : ARW?)'),
 ('C2', '0202', [542, 562, 600, 609], DG, 'SG', None, 'p.197 L03, signe de « oder ? » (aveugle : ARW)'),
 ('C4', '0202', [996, 1532, 1034, 1574], DK, 'HRT', None, 'p.197 L14, 1er signe de « kolben ? » (aveugle : SIG)'),
 ('C5', '0202', [583, 2055, 624, 2100], DK, 'HRT', None, 'p.197 L20, signe de « erkalten ? » (aveugle : ARW)'),
 ('C6', '0202', [854, 2142, 927, 2198], DG, 'SG', None, 'p.197 L21, signe de « findstu ? » (aveugle : ARW)'),
 ('K1', '0202', [980, 645, 1022, 690], DG, None, 'SIG', 'contrôle : p.197 L04, d de « und »'),
 ('K2', '0199', [1535, 1378, 1568, 1425], DK, None, 'SIG', 'contrôle : p.194 L13, d de « und »'),
 ('K3', '0199', [1576, 1385, 1602, 1430], MN, None, 'HASH', 'contrôle : p.194 L13, m de « morgens »'),
 ('K4', '0202', [1169, 408, 1221, 462], QQ, None, 'QQ', 'contrôle : p.197 L01, q de « quinta »'),
]
V2 = {'B1': [662, 410, 718, 452], 'A8': [1104, 877, 1146, 927], 'C4': [996, 1532, 1042, 1574], 'B3': [1488, 815, 1530, 862]}
Q = [(c, sc, V2.get(c, b), o, r, k, l) for c, sc, b, o, r, k, l in Q]
spec = {'planche': 'gerlach-p188-0312', 'seeds': {'questions': 1252312, 'options': 1252313}, 'images': IM,
        'forms': {k: {'lecture': v[0], 'ex': v[1]} for k, v in F.items()}, 'questions': []}
for code, scan, box, opts, ref, ctrl, lieu in Q:
    ctx = [box[0] - 60, box[1] - 18, box[2] + 60, box[3] + 18]
    d = {'code': code, 'cible': [scan, box], 'ctx': ctx, 'options': opts, 'lieu': lieu}
    if ctrl: d['controle'] = ctrl
    else: d['lecture_actuelle'] = ref
    spec['questions'].append(d)
json.dump(spec, open(os.path.join(OUT, 'spec-v2.json'), 'w'), ensure_ascii=False, indent=1)
print(len(spec['questions']), 'questions')
