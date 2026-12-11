#!/usr/bin/env python3
# usage: tronque_n29.py CHIFFRE.txt CLAIR.txt CLAIR_REF.txt CHIFFRE_REF.txt > CHIFFRE-tronque.txt  (amendement A1 de PREREG-347b)
# k = floor(0,9 × lettres normalisées du clair N29 / r), r = lettres normalisées du clair N30 / groupes (après cadre) du chiffre N30.
# Garde les k premiers groupes APRÈS la règle de cadre de mesure_plages_v2.py ; n'utilise aucune table ni aucun alignement.
import sys, re, math
here = __file__.rsplit('/', 1)[0]
exec(open(here + '/mesure_plages_v2.py').read().split('T = table(sys.argv[1])')[0])
r = len(clair(sys.argv[3])) / len(groups(sys.argv[4]))
k = math.floor(0.9 * len(clair(sys.argv[2])) / r)
G = groups(sys.argv[1])[:k]
print(f"# CHIFFRE-N29 tronqué (amendement A1) : r={r:.4f} lettres/groupe (N30), clair N29 = {len(clair(sys.argv[2]))} lettres, k={k} groupes sur {len(groups(sys.argv[1]))} (après cadre)")
print('L01 ' + ' '.join(G))
