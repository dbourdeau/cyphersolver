#!/usr/bin/env python3
# EN: the Presidency key of 7 June 1932 (5 periodic alphabets): load, encipher, decipher.
"""Clé de la Présidence (7/6/1932) : chiffre périodique à 5 alphabets.
Usage : presidencia.py CLE.txt dec TEXTE   |   presidencia.py CLE.txt enc TEXTE
Le texte chiffré est lu lettre par lettre (tirets, espaces ignorés) ; la position k (mod 5) choisit la colonne."""
import sys, string
def load(path):
    enc = {}
    for l in open(path, encoding='utf-8'):
        p = l.split()
        if len(p) == 6 and len(p[0]) == 1 and p[0].isupper():
            enc[p[0].lower()] = p[1:]
    cols = [{enc[c][k]: c for c in enc} for k in range(5)]
    for k in range(5):
        assert len(cols[k]) == 26, f'colonne {k+1} pas une permutation'
    return enc, cols
def dec(cols, txt, start=0):
    out, i = [], start
    for ch in txt.lower():
        if ch in string.ascii_lowercase:
            out.append(cols[i % 5][ch]); i += 1
    return ''.join(out)
def enc_(enc, txt):
    out, i = [], 0
    for ch in txt.lower():
        if ch in string.ascii_lowercase:
            out.append(enc[ch][i % 5]); i += 1
    return ''.join(out)
if __name__ == '__main__':
    e, c = load(sys.argv[1])
    print(dec(c, sys.argv[3]) if sys.argv[2] == 'dec' else enc_(e, sys.argv[3]))
