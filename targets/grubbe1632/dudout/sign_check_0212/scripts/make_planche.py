# -*- coding: utf-8 -*-
"""Planche grubbe-0212 : relecture aveugle SIGNE PAR SIGNE (Grubbe au Roi, Torgau 30 oct. 1632, Riksarkivet R0000791, images 259 et 260).
Règle : ../REGLE-SELECTION.md + ../spec.json (hachés AVANT, REGLE-SELECTION.sha256).
🔴 Images Riksarkivet : PRIVÉES. Sorties sur SPOF_2 + _planches-serve (réseau local) seulement ; jamais dans un dépôt, une PR ou le site.
Copie adaptée de cobham-1588/planche-0212/scripts/make_planche.py.
Lancement (python3 -I ignore le site utilisateur, où est Pillow) :
python3 -I -c "import sys,runpy;sys.path.append('/Users/bdudout/Library/Python/3.9/lib/python/site-packages');sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name='__main__')" make_planche.py [spec.json]"""
import os, sys, json, shutil, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import planche_core as pc
from PIL import Image
SPECNAME = sys.argv[1] if len(sys.argv) > 1 else 'spec-v2.json'
BASE = '/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/planches-prive/grubbe-0212/'
PRIV = BASE; BUILD = BASE + 'build'; os.makedirs(BUILD, exist_ok=True)
SERVE = '/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/_planches-serve/grubbe-0212/'
SPEC = json.load(open(os.path.join(OUT, SPECNAME), encoding='utf-8'))
IMG = dict(SPEC['images'])
CLAMP = {k: (0, Image.open(p).width) for k, p in IMG.items()}
F = SPEC['forms']
def opt(k): return (k, F[k]['lecture'], [(e[0], tuple(e[1]), '%s' % e[2]) for e in F[k]['ex']])
Q = []
for q in SPEC['questions']:
    d = dict(code=q['code'], lieu=q['lieu'], cible=(q['cible'][0], tuple(q['cible'][1])), ctx=tuple(q['ctx']),
             options=[opt(k) for k in q['options']])
    if 'controle' in q: d.update(controle=True, attendu=q['controle'])
    else: d['reference'] = q['lecture_actuelle']
    Q.append(d)
assert len(Q) == 9
pc.FOOTER = 'Riksarkivet, R0000791 images 259 et 260 — images privées, usage d’étude local, ne pas diffuser. Planche grubbe-0212.'
n = pc.build(BUILD, IMG, Q, 'grubbe-0212', 'Planche grubbe-0212 — signes douteux d’un chiffre de 1632',
             SPEC['seeds']['questions'], SPEC['seeds']['options'], CLAMP, 'Riksarkivet R0000791, images 259 (original) et 260 (double)')
key = json.load(open(os.path.join(BUILD, 'cle-PRIVEE.json')))
key['regle_sha256'] = ''.join(open(os.path.join(OUT, f)).read() for f in sorted(os.listdir(OUT)) if f.startswith('REGLE-SELECTION') and f.endswith('.sha256'))
key['lectures_actuelles'] = {q['code']: q.get('lecture_actuelle') for q in SPEC['questions']}
json.dump(key, open(PRIV + 'cle-PRIVEE-grubbe-0212.json', 'w'), ensure_ascii=False, indent=1)
os.remove(os.path.join(BUILD, 'cle-PRIVEE.json'))
os.makedirs(SERVE, exist_ok=True)
shutil.copy(os.path.join(BUILD, 'planche.html'), SERVE + 'planche.html')
h = hashlib.sha256(open(SERVE + 'planche.html', 'rb').read()).hexdigest()
print(n, 'questions ;', os.path.getsize(SERVE + 'planche.html'), 'octets ;', h)
print('places :', key['equilibre_positions'])
