# -*- coding: utf-8 -*-
"""v2 (02/12, avant toute réponse, après contrôle à l'œil des vignettes v1 jamais montrées) : boîtes recalées (7 de 79 kunna, 23 de fotfolket, 57 de Brunswiich, 51 de Churfyrstlige, 7 de 47 Magdeburg, E1 bas, D2 haut). Écrit spec-v2.json ; v1 = spec.json.
Écrit spec.json de la planche grubbe-0212 (relecture aveugle signe par signe, Grubbe au Roi, Torgau 30 oct. 1632,
Riksarkivet R0000791 images 259 = original glosé, 260 = « Doublett »), 02/12/2026.
Boîtes relevées à la main sur les images pleine résolution (zooms quadrillés au pas de 10 px), AVANT toute vignette.
Une boîte = UN signe (un chiffre ; pour E1/E2, le petit groupe interlinéaire entier). Règle : ../REGLE-SELECTION.md.
Copie adaptée de cobham-1588/planche-0212/scripts/make_spec.py."""
import json, os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = '/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/riksarkivet-gaii-2026-11-13/img/full/'
IM = {'259': D + 'R0000791_00259.jpg', '260': D + 'R0000791_00260.jpg'}
# Formes : chiffres ou groupes de mots SÛRS (FICHE-LECTURE-grubbe.md), jamais une cible ni un contrôle.
# Préfixes : F = 1er chiffre d'un groupe de 259 ; S = 2e chiffre d'un groupe de 259 ; G = groupe entier de 260.
F = {
 'F7': ('7 (1er chiffre)', [['259', [2917, 643, 2940, 692], '259 r. 3, 79 de « kunna »'], ['259', [3511, 628, 3539, 668], '259 r. 3, 72 de « Magdeburg »']]),
 'F8': ('8 (1er chiffre)', [['259', [3892, 800, 3922, 840], '259 r. 5, 82 de « fotfolket »'], ['259', [4428, 800, 4455, 840], '259 r. 5, 83 de « fotfolket »']]),
 'F4': ('4 (1er chiffre)', [['259', [2728, 645, 2760, 690], '259 r. 3, 44 de « kunna »'], ['259', [3348, 640, 3380, 685], '259 r. 3, 46 de « wid »'], ['259', [3678, 628, 3706, 680], '259 r. 3, 47 de « Magdeburg »']]),
 'S4': ('4 (2e chiffre)', [['259', [2776, 645, 2813, 690], '259 r. 3, 44 de « kunna »'], ['259', [3848, 802, 3872, 845], '259 r. 5, 64 de « fotfolket »']]),
 'S7': ('7 (2e chiffre)', [['259', [3716, 625, 3752, 670], '259 r. 3, 47 de « Magdeburg »'], ['259', [4136, 625, 4168, 690], '259 r. 3, 77 de « Magdeburg »']]),
 'G57': ('57', [['260', [4018, 588, 4085, 640], '260 l. 3, « wid »'], ['260', [4728, 812, 4790, 858], '260 l. 6, « Brunswiich »']]),
 'G51': ('51', [['260', [3835, 1080, 3885, 1128], '260 l. 10, « wid »'], ['260', [3708, 1528, 3762, 1575], '260 l. 16, « Churfyrstlige »']]),
 'G54': ('54', [['260', [3500, 858, 3557, 905], '260 l. 7, « hemptas » (seul 54 net d’un mot sûr hors rangées glosées)']]),
 'G25': ('25', [['260', [3048, 1080, 3105, 1125], '260 l. 10, « rendevous »'], ['260', [4098, 1315, 4145, 1360], '260 l. 13, « tusende »']]),
 'G23': ('23', [['260', [3080, 775, 3153, 825], '260 l. 6, « fotfolket »'], ['260', [3050, 1444, 3108, 1490], '260 l. 15, « effective »']]),
 'G15': ('15', [['260', [3628, 1078, 3690, 1125], '260 l. 10, « rendevous »'], ['260', [3994, 1315, 4050, 1360], '260 l. 13, « tusende »']]),
}
# code, page, boîte, options, lecture actuelle (référence), contrôle attendu, lieu, contexte (None = cadre standard)
Q = [
 ('D1', '259', [3878, 458, 3907, 494], ['F7', 'F8'], 'F8', None, '259 rangée glosée 1, 1er chiffre de « 85 » (260 : 75) ; glose g', [3648, 450, 4137, 502]),
 ('D2', '259', [3233, 558, 3263, 597], ['F7', 'F4'], 'F4', None, '259 rangée glosée 2, 1er chiffre de « 45 » (260 : 75) ; glose g', [3003, 553, 3493, 606]),
 ('D3', '259', [4097, 456, 4122, 492], ['S7', 'S4'], 'S4', None, '259 rangée glosée 1, 2e chiffre de « 14 » (260 : 17) ; glose s', [3867, 450, 4352, 502]),
 ('D4', '259', [3245, 975, 3270, 1020], ['S7', 'S4'], 'S4', None, '259 r. 7, 2e chiffre de « 54 » dans « wid » (260 l. 8 : 57)', None),
 ('E1', '260', [4140, 716, 4208, 750], ['G25', 'G23', 'G15'], 'G25', None, '260 l. 5 (TRANS ligne 5), petit groupe interlinéaire au-dessus de 83 dans ‹eftreendeel›', None),
 ('E2', '260', [3096, 2374, 3150, 2408], ['G57', 'G51', 'G54'], 'G57', None, '260 l. 28 (TRANS ligne 28), petit groupe interlinéaire au-dessus de 83 dans ‹tiiset›', None),
 ('K1', '259', [2993, 640, 3022, 690], ['F7', 'F8'], None, 'F7', 'contrôle : 259 r. 3, 7 de « 78 » dans « kunna »', None),
 ('K2', '259', [4262, 800, 4295, 845], ['F7', 'F4'], None, 'F4', 'contrôle : 259 r. 5, 1er 4 de « 44 » dans « fotfolket »', None),
 ('K3', '260', [3718, 1080, 3790, 1128], ['G57', 'G51', 'G54'], None, 'G57', 'contrôle : 260 l. 10, 57 de « wid » (wid Magdeburg)', None),
]
spec = {'planche': 'grubbe-0212', 'seeds': {'questions': 20261207, 'options': 20261208}, 'images': IM,
        'forms': {k: {'lecture': v[0], 'ex': v[1]} for k, v in F.items()}, 'questions': []}
for code, page, box, opts, ref, ctrl, lieu, ctx in Q:
    for k in opts:  # garde-fou : aucune forme ne reprend la boîte d'une cible ou d'un contrôle (ni ne la chevauche)
        for ex in F[k][1]:
            b = ex[1]
            assert not (ex[0] == page and b[0] < box[2] and box[0] < b[2] and b[1] < box[3] and box[1] < b[3]), (code, k)
    for code2, page2, box2, *_ in Q:  # aucune forme sur une autre cible/un contrôle
        for k in F:
            for ex in F[k][1]:
                b = ex[1]
                assert not (ex[0] == page2 and b[0] < box2[2] and box2[0] < b[2] and b[1] < box2[3] and box2[1] < b[3]), (code2, k)
    if ctx is None:  # contexte : groupe sur sa ligne, voisins visibles ; cadres D1-D3 serrés pour exclure les gloses de 259
        ctx = [max(0, box[0] - 230), box[1] - 40, box[2] + 230, box[3] + 35]
    d = {'code': code, 'cible': [page, box], 'ctx': ctx, 'options': opts, 'lieu': lieu}
    if ctrl: d['controle'] = ctrl
    else: d['lecture_actuelle'] = ref
    spec['questions'].append(d)
json.dump(spec, open(os.path.join(OUT, 'spec-v2.json'), 'w'), ensure_ascii=False, indent=1)
print(len(spec['questions']), 'questions')
