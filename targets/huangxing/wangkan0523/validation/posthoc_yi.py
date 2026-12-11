#!/usr/bin/env python3
"""APRES COUP (non pré-enregistré) : même décodeur, la syllabe latine "yi" lue comme un seul kana (i ou wi)."""
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(H, 'mesure_3kana.py')).read().split("lines = [l.split")[0]
g = {'__file__': os.path.join(H, 'mesure_3kana.py')}; exec(src, g)
lines = [l.split('#')[0] for l in open(sys.argv[1], encoding='utf8')]
s = ''.join(''.join(ch for ch in l.lower() if ch.isalpha()) for l in lines)
for name, rep in (('yi->i', 'i'), ('yi->wi', 'wi')):
    k = g['kana'](s.replace('yi', rep)); out = g['decode'](k, g['S1'], g['S2'], g['S3'])
    t = ''.join(ch or '□' for _, _, ch in out)
    print(name, 'kana', len(k), 'reste', len(k) % 3, 'avec_caractere', sum(1 for _, _, c in out if c), '/', len(out), 'termes', g['termes'](t))
    print(t)
    print(' '.join(f"{'-'.join(x)}={c}{ch or '□'}" for x, c, ch in out))
