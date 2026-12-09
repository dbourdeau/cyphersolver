#!/usr/bin/env python3
# EN: decodes a transcription with the Presidency key; modes normal / inverse (tables swapped) / f9r (hand correction T col.2 = q).
"""Décodage mécanique d'une transcription par la clé de la Présidence (5 alphabets, période remise à 1 à chaque groupe).
Usage : dec_pres.py TRANSCRIPTION.txt [normal|inverse]
Transcription : lignes '#' ignorées ; [CLAIR: ...] recopié ; groupes chiffrés séparés par '-' ou espaces ;
'?' = lettre illisible (compte une position) ; 'x/y' interdit (choisir une lecture, noter l'autre en commentaire).
normal  = le chiffreur a utilisé « Para transmitir » (déchiffrer = inverse de cette table) ;
inverse = le chiffreur a utilisé « Para traducir » pour chiffrer (déchiffrer = appliquer « Para transmitir »).
f9r     = comme normal, mais avec la correction manuscrite de f. 9r (T, colonne 2 : « q » au lieu de « g ») :
          en colonne 2, chiffré « q » -> t (J donnerait aussi q : ambiguïté j/t, t retenu), chiffré « g » -> ?."""
import re, sys, os
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
sys.path.insert(0, H)
from presidencia import load
enc, cols = load(os.path.join(R, 'key_presidencia_1932.txt'))
mode = sys.argv[2] if len(sys.argv) > 2 else 'normal'
def dgroup(g):
    out = []
    for i, ch in enumerate(g):
        if ch == '?':
            out.append('?')
        elif mode in ('normal', 'f9r'):
            if mode == 'f9r' and i % 5 == 1 and ch in 'qg':
                out.append('t' if ch == 'q' else '?')
            else:
                out.append(cols[i % 5].get(ch, '?'))
        else:
            out.append(enc.get(ch, ['?'] * 5)[i % 5])
    return ''.join(out)
for line in open(sys.argv[1], encoding='utf-8'):
    if line.startswith('#') or not line.strip():
        continue
    res = []
    for p in re.split(r'(\[CLAIR:[^\]]*\])', line.rstrip('\n')):
        if p.startswith('[CLAIR:'):
            res.append(p)
        else:
            for g in re.findall(r'[a-z?]+', p.lower()):
                res.append(dgroup(g))
    print(' '.join(res))
