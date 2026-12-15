# -*- coding: utf-8 -*-
"""Écrit spec.json de la planche darmstadt-0112 (boîtes = composantes connexes de work/R_comps.json, élargies de 3 px, vérifiées à l'œil)."""
import json, os
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IM = {'R': 'RECUS-ARCHIVES/stadta-darmstadt-45-57-landsberg-nr23-2026-11-30/20261130_093945_recto-1865.jpg'}
def p(b): return [b[0] - 3, b[1] - 3, b[2] + 3, b[3] + 3]
F = {
 'Ft': ('t (une barre courte)', [['R', p([1840, 462, 1878, 501]), 'R03 comp. 53'], ['R', p([2067, 464, 2100, 499]), 'R03 comp. 56'], ['R', p([2169, 468, 2205, 497]), 'R03 comp. 59']]),
 'FT': ('T (deux barres / barre longue)', [['R', [1766, 459, 1811, 500], 'R03 comp. 52'], ['R', [2104, 461, 2153, 498], 'R03 comp. 57'], ['R', p([1694, 330, 1744, 359]), 'R01 comp. 3']]),
 'Fl': ('l bouclé', [['R', [1503, 380, 1560, 441], 'R02 atlas R17'], ['R', p([1608, 820, 1649, 856]), 'R08 comp. 200']]),
}
G = ['Ft', 'FT', 'Fl']
Q = [
 ('D1', [1608, 383, 1650, 431], 'Ft', None, 'R02, dernier signe de « l+t » ({leicht})'),
 ('D2', [2186, 594, 2236, 637], 'Ft', None, 'R05, « t » de « Ooot.r » ({untereinander})'),
 ('D3', [1714, 746, 1763, 787], 'FT', None, 'R07, « T » de « 8rcT6.t » ({großes})'),
 ('K1', [1599, 325, 1676, 362], None, 'Ft', 'contrôle : R01 titre, 1er signe (S de Statuten)'),
 ('K2', p([2211, 463, 2251, 495]), None, 'FT', 'contrôle : R03 « tTr » (t de streng)'),
 ('K3', [1641, 461, 1686, 510], None, 'Fl', 'contrôle : R03 « -l-8T » (l, atlas R58)'),
]
spec = {'planche': 'darmstadt-0112', 'seeds': {'questions': 1865121, 'options': 1865122}, 'images': IM,
        'forms': {k: {'lecture': v[0], 'ex': v[1]} for k, v in F.items()}, 'questions': []}
for code, box, ref, ctrl, lieu in Q:
    ctx = [box[0] - 55, box[1] - 10, box[2] + 55, box[3] + 10]
    d = {'code': code, 'cible': ['R', box], 'ctx': ctx, 'options': G, 'lieu': lieu}
    if ctrl: d['controle'] = ctrl
    else: d['lecture_actuelle'] = ref
    spec['questions'].append(d)
json.dump(spec, open(os.path.join(OUT, 'spec-v2.json'), 'w'), ensure_ascii=False, indent=1)
print(len(spec['questions']), 'questions')
