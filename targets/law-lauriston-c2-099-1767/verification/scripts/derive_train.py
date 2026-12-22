"""Dérive mécaniquement un fichier d'entraînement/mesure : accolades retirées, ‹…› retiré, codes marqués ? retirés.
usage: derive_train.py IN OUT"""
import sys, re
out = []
for l in open(sys.argv[1], encoding='utf-8'):
    if l.startswith('#') or '|' not in l: out.append(l); continue
    a, b = l.rstrip('\n').split('|', 1)
    a = re.sub(r'‹[^›]*›', ' ', a).replace('{', '').replace('}', '')
    toks = [t for t in b.split() if re.fullmatch(r'\d+', t)]
    out.append(a.strip() + ' | ' + ' '.join(toks) + '\n')
open(sys.argv[2], 'w', encoding='utf-8').writelines(out)
