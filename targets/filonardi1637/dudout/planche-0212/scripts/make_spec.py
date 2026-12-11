# -*- coding: utf-8 -*-
"""v2 (02/12, avant toute réponse, après contrôle à l'œil des vignettes v1 jamais montrées) : boîtes recalées Q01, Q02, Q07, Q08, K4. Écrit spec-v2.json ; v1 = spec.json.
Écrit spec.json de la planche carpentras-ms437-0212 (Ms 437, système A, f. 174r et 188r), 02/12/2026.
Boîtes relevées à la main sur les vues pleine résolution (quadrillage au pas de 10 px, zoom ×6) AVANT toute vignette.
Une boîte = UN chiffre. Coordonnées = pixels de la vue double citée. Règle : ../REGLE-SELECTION.md.
Copie adaptée de campori-charles5/planche-0212/scripts/make_spec.py.
🔴 Images Inguimbertine privées. Cadres de contexte choisis sans mot en clair (le clair intercalé de 174r.03/04/10/11 et 188r.05/06/11/13 est hors cadre)."""
import json, os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = '/Volumes/SPOF_2/Archives-Veille-cyber/RECUS-ARCHIVES/carpentras-inguimbertine-SBM-26-261-2026-12-02/'
IM = {'f174': R + 'Ms 437 fol 173v-174r.jpg', 'f188': R + 'Ms 437 fol 187v-188r.jpg'}
# Formes = chiffres SÛRS de la même main (lecture concordante transcription / image, hors de toute cible et de tout contrôle).
F = {
 'F_1': ('1', [['f188', [4876, 1627, 4889, 1657], '188r.10 « 0217 » (1)'], ['f188', [4180, 664, 4193, 696], '188r.02 « 5158 » (1)']]),
 'F_4': ('4', [['f188', [4988, 1622, 5014, 1656], '188r.10 « 6741 » (4)'], ['f174', [3741, 591, 3761, 624], '174r.01 « 0846 » (4)']]),
 'F_7': ('7', [['f188', [4966, 1628, 4990, 1654], '188r.10 « 6741 » (7)'], ['f188', [4130, 668, 4155, 695], '188r.02 « 6775 » (2e 7)']]),
 'F_5': ('5', [['f188', [4199, 661, 4218, 693], '188r.02 « 5158 » (2e 5)'], ['f188', [3121, 1428, 3139, 1463], '188r.08 « 0562 » (5)']]),
 'F_8': ('8', [['f174', [3799, 587, 3821, 627], '174r.01 « 4683 » (8)'], ['f174', [4599, 917, 4621, 955], '174r.04 « 0683 » (8)']]),
 'F_3': ('3', [['f188', [4054, 664, 4076, 703], '188r.02 « 0367 » (3)'], ['f174', [4737, 917, 4754, 953], '174r.04 « 1433 » (3)']]),
 'F_6': ('6 (б)', [['f188', [4946, 1606, 4966, 1654], '188r.10 « 4674 » (б devant 7)'], ['f188', [4085, 651, 4101, 701], '188r.02 « 0367 » (б devant 7)']]),
 'F_0': ('0', [['f188', [3098, 1430, 3113, 1461], '188r.08 « 4505 » (0)'], ['f174', [3224, 1088, 3241, 1121], '174r.05 « 1302 » (0)']]),
}
G17 = ['F_1', 'F_4', 'F_7']   # 14/41 et 4 isolé
G5 = ['F_5', 'F_8', 'F_3']    # 5 en trop de 188r.02
G6 = ['F_6', 'F_0', 'F_5']    # le 6 des passages « 6 2 »
Q = [  # code, page, boîte, options, lecture actuelle (référence d'équilibrage), contrôle attendu, lieu, cadre de contexte
 ('Q01', 'f174', [3866, 591, 3894, 627], G17, 'F_4', None, '174r.01 rang 39 : 4 de « 8334133 »', [3700, 560, 4060, 650]),
 ('Q02', 'f174', [3895, 590, 3911, 627], G17, 'F_1', None, '174r.01 rang 40 : 1 de « 8334133 »', [3720, 560, 4080, 650]),
 ('Q03', 'f174', [4675, 917, 4688, 956], G17, 'F_1', None, '174r.04 rang 55 : 1 de « 8331433 »', [4520, 885, 4860, 975]),
 ('Q04', 'f174', [4686, 916, 4719, 954], G17, 'F_4', None, '174r.04 rang 56 : 4 de « 8331433 »', [4540, 885, 4880, 975]),
 ('Q05', 'f188', [4157, 661, 4181, 698], G5, 'F_5', None, '188r.02 rang 45 : 5 après « 677 »', [4000, 635, 4320, 720]),
 ('Q06', 'f188', [4917, 1624, 4946, 1658], G17, 'F_4', None, '188r.10 rang 76 : 4 isolé de « 0217 4 674 »', [4780, 1595, 5080, 1680]),
 ('Q07', 'f188', [3130, 1938, 3147, 1975], G6, 'F_6', None, '188r.12 rang 3 : 6 de « 95 62 05 »', [3040, 1915, 3300, 1995]),
 ('Q08', 'f174', [3266, 1080, 3286, 1124], G6, 'F_6', None, '174r.05 rang 12 : 6 de « 0262 »', [3140, 1050, 3420, 1145]),
 ('Q09', 'f188', [3141, 1427, 3158, 1461], G6, 'F_6', None, '188r.08 rang 5 : 6 de « 0562 »', [3060, 1400, 3300, 1480]),
 ('K1', 'f188', [4889, 1628, 4913, 1656], G17, None, 'F_7', 'contrôle : 188r.10 « 0217 » (7 sûr)', [4780, 1595, 5080, 1680]),
 ('K2', 'f188', [5018, 1621, 5030, 1654], G17, None, 'F_1', 'contrôle : 188r.10 « 7418 » (1 sûr)', [4880, 1595, 5180, 1680]),
 ('K3', 'f174', [3776, 587, 3794, 624], G6, None, 'F_6', 'contrôle : 174r.01 « 4683 » (б sûr, devant 8)', [3660, 560, 3960, 650]),
 ('K4', 'f188', [3082, 1428, 3100, 1466], G5, None, 'F_5', 'contrôle : 188r.08 « 4505 » (1er 5 sûr)', [3040, 1400, 3260, 1480]),
]
spec = {'planche': 'carpentras-ms437-0212', 'seeds': {'questions': 20261211, 'options': 20261212}, 'images': IM,
        'forms': {k: {'lecture': v[0], 'ex': v[1]} for k, v in F.items()}, 'questions': []}
def chevauche(a, b): return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])
for code, page, box, opts, ref, ctrl, lieu, ctx in Q:
    for k in opts:  # garde-fou : aucun exemple ne recouvre une cible ou un contrôle (au-delà de 3 px de bord commun)
        for ex in F[k][1]:
            for code2, page2, box2, *_ in Q:
                if ex[0] == page2:
                    shr = [box2[0] + 3, box2[1] + 3, box2[2] - 3, box2[3] - 3]
                    assert not chevauche(ex[1], shr), (code, k, ex[2], code2)
    assert ctx[0] <= box[0] and ctx[2] >= box[2] and ctx[1] <= box[1] and ctx[3] >= box[3], code
    d = {'code': code, 'cible': [page, box], 'ctx': ctx, 'options': opts, 'lieu': lieu}
    if ctrl: d['controle'] = ctrl
    else: d['lecture_actuelle'] = ref
    spec['questions'].append(d)
json.dump(spec, open(os.path.join(OUT, 'spec-v2.json'), 'w'), ensure_ascii=False, indent=1)
print(len(spec['questions']), 'questions')
