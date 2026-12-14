# -*- coding: utf-8 -*-
"""Planche darmstadt-0112 : relecture aveugle de trois signes t/T (StadtA Darmstadt 45/57 Nr. 23, statuts 1865).
Règle : ../REGLE-SELECTION.md + ../spec.json (hachés avant, REGLE-SELECTION.sha256). Images privées (photos d'un bénévole, Stadtarchiv Darmstadt) :
sorties sur SPOF_2 + _planches-serve (réseau local) seulement."""
import os, sys, json, shutil, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import planche_core as pc
from PIL import Image
ROOT = '/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/'
BASE = ROOT + 'darmstadt-becker-1865/planche-0112/'
PRIV = BASE + 'prive/'; BUILD = BASE + 'build'; os.makedirs(BUILD, exist_ok=True); os.makedirs(PRIV, exist_ok=True)
SERVE = '/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/_planches-serve/darmstadt-0112/'
SPEC = json.load(open(os.path.join(OUT, 'spec-v2.json'), encoding='utf-8'))
IMG = {k: ROOT + v for k, v in SPEC['images'].items()}
CLAMP = {k: (0, Image.open(p).width) for k, p in IMG.items()}
F = SPEC['forms']
def opt(k): return (k, F[k]['lecture'], [(e[0], tuple(e[1]), 'vue %s, %s' % (e[0], e[2])) for e in F[k]['ex']])
Q = []
for q in SPEC['questions']:
    d = dict(code=q['code'], lieu=q['lieu'], cible=(q['cible'][0], tuple(q['cible'][1])), ctx=tuple(q['ctx']),
             options=[opt(k) for k in q['options']])
    if 'controle' in q: d.update(controle=True, attendu=q['controle'])
    else: d['reference'] = q['lecture_actuelle']
    Q.append(d)
assert len(Q) == 6
pc.FOOTER = 'Stadtarchiv Darmstadt 45/57 Nr. 23 (photos d'un bénévole) — images privées, usage d’étude local, ne pas diffuser. Planche darmstadt-0112.'
n = pc.build(BUILD, IMG, Q, 'darmstadt-0112', 'Planche darmstadt-0112 — trois signes douteux d’un chiffre à symboles (1865)',
             SPEC['seeds']['questions'], SPEC['seeds']['options'], CLAMP, 'StadtA Darmstadt 45/57 Nr. 23, recto')
key = json.load(open(os.path.join(BUILD, 'cle-PRIVEE.json')))
key['regle_sha256'] = open(os.path.join(OUT, 'REGLE-SELECTION.sha256')).read() + open(os.path.join(OUT, 'REGLE-SELECTION-v2.sha256')).read()
key['lectures_actuelles'] = {q['code']: q.get('lecture_actuelle') for q in SPEC['questions']}
json.dump(key, open(PRIV + 'cle-PRIVEE-darmstadt-0112.json', 'w'), ensure_ascii=False, indent=1)
os.remove(os.path.join(BUILD, 'cle-PRIVEE.json'))
os.makedirs(SERVE, exist_ok=True)
shutil.copy(os.path.join(BUILD, 'planche.html'), SERVE + 'planche.html')
h = hashlib.sha256(open(SERVE + 'planche.html', 'rb').read()).hexdigest()
print(n, 'questions ;', os.path.getsize(SERVE + 'planche.html'), 'octets ;', h)
print('places :', key['equilibre_positions'])
