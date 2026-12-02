# -*- coding: utf-8 -*-
"""Planche gerlach-p188-0312 : relecture aveugle des signes douteux (de/g, d/k, m/n, q/w) de Gerlach, Wellcome MS.309 pp.188-207.
Règle : ../REGLE-SELECTION.md + ../spec.json (hachés avant, REGLE-SELECTION.sha256). Images Wellcome (Public Domain Mark) sur SPOF_2 ;
sorties sur SPOF_2 + _planches-serve (réseau local). Copie adaptée de courtin-1657/planche-0312/scripts/make_planche.py."""
import os, sys, json, shutil, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import planche_core as pc
from PIL import Image
SPECNAME = sys.argv[1] if len(sys.argv) > 1 else 'spec-v2.json'
ROOT = '/Volumes/SPOF_2/Archives-Veille-cyber/dechiffrements-europe/'
BASE = ROOT + 'gerlach1252/p188-207/planche-0312/'
PRIV = BASE + 'prive/'; BUILD = BASE + 'build'; os.makedirs(BUILD, exist_ok=True); os.makedirs(PRIV, exist_ok=True)
SERVE = '/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/_planches-serve/gerlach-p188-0312/'
SPEC = json.load(open(os.path.join(OUT, SPECNAME), encoding='utf-8'))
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
assert len(Q) == 26
pc.FOOTER = 'Wellcome Collection, MS.309 — Public Domain Mark. Planche gerlach-p188-0312.'
n = pc.build(BUILD, IMG, Q, 'gerlach-p188-0312', 'Planche gerlach-p188-0312 — signes douteux d’un manuscrit chiffré (XVIIᵉ s.)',
             SPEC['seeds']['questions'], SPEC['seeds']['options'], CLAMP, 'Wellcome MS.309, scans 0193, 0195, 0199, 0202, 0203, 0207, 0209')
key = json.load(open(os.path.join(BUILD, 'cle-PRIVEE.json')))
key['regle_sha256'] = ''.join(open(os.path.join(OUT, f)).read() for f in sorted(os.listdir(OUT)) if f.startswith('REGLE-SELECTION') and f.endswith('.sha256'))
key['lectures_actuelles'] = {q['code']: q.get('lecture_actuelle') for q in SPEC['questions']}
json.dump(key, open(PRIV + 'cle-PRIVEE-gerlach-p188-0312.json', 'w'), ensure_ascii=False, indent=1)
os.remove(os.path.join(BUILD, 'cle-PRIVEE.json'))
os.makedirs(SERVE, exist_ok=True)
shutil.copy(os.path.join(BUILD, 'planche.html'), SERVE + 'planche.html')
h = hashlib.sha256(open(SERVE + 'planche.html', 'rb').read()).hexdigest()
print(n, 'questions ;', os.path.getsize(SERVE + 'planche.html'), 'octets ;', h)
print('places :', key['equilibre_positions'])
