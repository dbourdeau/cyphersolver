#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Décodeur v3. Usage : python3 dec_v3.py CLE-V3.tsv TRANSCRIPTION.txt
Règles : jeton débarrassé des « ? » ; valeur = première lettre grecque de la colonne « lettre » pour le jeton exact ;
jeton exact absent -> valeur du code de base (avant le point), SAUF pour les codes de MARQUE_CHANGE_LETTRE (la marque
change la lettre) -> non résolu, rendu <jeton> ; « — » ou inconnu -> <jeton> ; « ?? » -> [?] ; « | » -> espace ;
« / » -> « · » ; texte entre crochets recopié tel quel.
Dernière ligne : # signes N résolus M couverture X illisibles K"""
import sys, re

# Codes dont la marque change la lettre (d'après CLE-V3.tsv) : S08 (S08 et S08.1b = une lettre, S08.ta = une autre).
MARQUE_CHANGE_LETTRE = {'S08'}

def grec(c):
    return 'Ͱ' <= c <= 'Ͽ' or 'ἀ' <= c <= '῿'

def charge(path):
    cle = {}
    for i, l in enumerate(open(path, encoding='utf-8')):
        p = l.rstrip('\n').split('\t')
        if i == 0 or len(p) < 2: continue
        v = next((c for c in p[1] if grec(c)), None)
        cle[p[0].strip()] = v
    return cle

def main():
    cle = charge(sys.argv[1]); N = M = K = 0
    for l in open(sys.argv[2], encoding='utf-8'):
        l = l.rstrip('\n')
        m = re.match(r'(L\d+)\s+(.*)$', l)
        if not m: continue
        out = []
        for t in re.findall(r'\[[^\]]*\]|\S+', m.group(2)):
            if t.startswith('['): out.append(' ' + t + ' '); continue
            if t == '|': out.append(' '); continue
            if t == '/': out.append('·'); continue
            N += 1
            if t.strip('?') == '': K += 1; out.append('[?]'); continue
            j = t.replace('?', ''); b = j.split('.')[0]
            if j in cle: v = cle[j]
            elif b in MARQUE_CHANGE_LETTRE: v = None
            else: v = cle.get(b)
            if v: M += 1; out.append(v)
            else: out.append('<' + j + '>')
        print(m.group(1), re.sub(r' +', ' ', ''.join(out)).strip())
    print('# signes %d résolus %d couverture %.1f %% illisibles %d' % (N, M, 100.0 * M / max(1, N), K))

if __name__ == '__main__':
    main()
