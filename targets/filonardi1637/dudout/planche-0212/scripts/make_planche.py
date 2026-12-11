# -*- coding: utf-8 -*-
"""Planche carpentras-ms437-0212 : relecture aveugle CHIFFRE PAR CHIFFRE (Inguimbertine, Ms 437, système A, f. 174r et 188r).
Règle : ../REGLE-SELECTION.md + ../spec.json (hachés AVANT, REGLE-SELECTION.sha256).
🔴 Images Inguimbertine privées : sorties sur SPOF_2 + _planches-serve (réseau local) seulement ; jamais dans un dépôt, une PR ou le site.
Copie adaptée de campori-charles5/planche-0212/scripts/make_planche.py."""
import os, sys, json, shutil, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import planche_core as pc
from PIL import Image
SPECNAME = sys.argv[1] if len(sys.argv) > 1 else 'spec.json'
BASE = '/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/planches-prive/carpentras-ms437-0212/'
PRIV = BASE; BUILD = BASE + 'build'; os.makedirs(BUILD, exist_ok=True)
SERVE = '/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/_planches-serve/carpentras-ms437-0212/'
SPEC = json.load(open(os.path.join(OUT, SPECNAME), encoding='utf-8'))
IMG = dict(SPEC['images'])
CLAMP = {k: (0, Image.open(p).width) for k, p in IMG.items()}
F = SPEC['forms']
def opt(k): return (k, F[k]['lecture'], [(e[0], tuple(e[1]), '%s, %s' % (e[0], e[2])) for e in F[k]['ex']])
Q = []
for q in SPEC['questions']:
    d = dict(code=q['code'], lieu=q['lieu'], cible=(q['cible'][0], tuple(q['cible'][1])), ctx=tuple(q['ctx']),
             options=[opt(k) for k in q['options']])
    if 'controle' in q: d.update(controle=True, attendu=q['controle'])
    else: d['reference'] = q['lecture_actuelle']
    Q.append(d)
assert len(Q) == 13
pc.FOOTER = 'Bibliothèque-musée Inguimbertine, Carpentras (Ms 437) — image privée, usage d’étude local, ne pas diffuser. Planche carpentras-ms437-0212.'
n = pc.build(BUILD, IMG, Q, 'carpentras-ms437-0212', 'Planche carpentras-ms437-0212 — chiffres douteux (Ms 437, 1637)',
             SPEC['seeds']['questions'], SPEC['seeds']['options'], CLAMP, 'Carpentras, Inguimbertine, Ms 437, f. 174r et 188r (vues SBM-26-261)')
key = json.load(open(os.path.join(BUILD, 'cle-PRIVEE.json')))
key['regle_sha256'] = ''.join(open(os.path.join(OUT, f)).read() for f in sorted(os.listdir(OUT)) if f.startswith('REGLE-SELECTION') and f.endswith('.sha256'))
key['lectures_actuelles'] = {q['code']: q.get('lecture_actuelle') for q in SPEC['questions']}
json.dump(key, open(PRIV + 'cle-PRIVEE-carpentras-ms437-0212.json', 'w'), ensure_ascii=False, indent=1)
os.remove(os.path.join(BUILD, 'cle-PRIVEE.json'))
os.makedirs(SERVE, exist_ok=True)
shutil.copy(os.path.join(BUILD, 'planche.html'), SERVE + 'planche.html')
h = hashlib.sha256(open(SERVE + 'planche.html', 'rb').read()).hexdigest()
print(n, 'questions ;', os.path.getsize(SERVE + 'planche.html'), 'octets ;', h)
print('places :', key['equilibre_positions'])
