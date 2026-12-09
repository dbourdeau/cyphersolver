#!/usr/bin/env python3
"""Clave N° 2 (GARV..2.3.1 f. 24r) : transposition en diagonales sur lignes de 20 lettres.
Ordre de lecture : pour chaque paire de colonnes (2k, 2k+1) : descente (r, 2k + r%2) r=0..n-1, puis remontée (r, 2k+1 - r%2) r=n-1..0.
encode(texte) / decode(chiffré) ; vérifié sur l'exemple du f. 24r. Usage : clave2.py decode GROUPES... [--width 20]"""
import sys
def order(n, w=20):
    o = []
    for k in range(0, w, 2):
        o += [(r, k + r % 2) for r in range(n)]
        o += [(r, k + 1 - r % 2) for r in range(n - 1, -1, -1)]
    return o
def encode(p, w=20):
    n = len(p) // w; return ''.join(p[r*w+c] for r, c in order(n, w))
def decode(c, w=20):
    n = len(c) // w; g = [[None]*w for _ in range(n)]
    for ch, (r, col) in zip(c, order(n, w)): g[r][col] = ch
    return '\n'.join(''.join(x or '?' for x in row) for row in g)
if __name__ == '__main__':
    ex = 'ORDENEUNAINSPECCIONMINUCIOSADELCAUCEDELAQUEBRADACAYUCAHASTADOSKILOMETROSARRIBADESUDESEMBOCADURAPUNTOAVISERESULTADOGASESK'
    assert encode(ex) == 'ONQSSVAUOUIRDCEIDSIEKBUENOROSREELAIEUADEMSEBMASNAECROLUCTADINCYSAATDOULSPUCRUODRAAAECEHIAAGPRACCIESAUESNBTDONAAETKSODDLM', encode(ex)
    c = ''.join(sys.argv[2:]).replace(',', '').replace(' ', '')
    print(len(c)); print(decode(c))
