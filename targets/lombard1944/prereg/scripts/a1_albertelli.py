# Approche A (apres gel) : cle-poeme d'Albertelli (p. 177, selon Thomas chez Schmeh), cles fixes, aucun reglage.
# Formes : 29 lettres (Thomas, corrigee) et 27 lettres (Baertl). Conventions : K1 = K2 = cle entiere ; coupes aux
# frontieres de mots dans les deux ordres. Variantes du chiffre : V320, VGAP, VSGB. Accord aligne sur les lettres
# d'ENTRAINEMENT seulement. -> ../mesure/a1_albertelli.txt
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
FORMS = {'thomas29': ['NATURE', 'COULEURS', 'LE', 'LE', 'COUCHER', 'TOUT'], 'baertl27': ['NATURE', 'COULEUR', 'LE', 'LE', 'COUCHE', 'TOUT']}
out = open(os.path.join(BASE, 'mesure', 'a1_albertelli.txt'), 'w'); out.write('# forme convention variante accord_train\n'); best = (0, '')
for fname, words in FORMS.items():
    full = ''.join(words); convs = [('K1=K2=' + full, full, full)]
    for i in range(1, len(words)):
        a, b = ''.join(words[:i]), ''.join(words[i:]); convs += [(a + '/' + b, a, b), (b + '/' + a, b, a)]
    for name, k1, k2 in convs:
        for v in ('V320', 'VGAP', 'VSGB'):
            C = variant(v).replace('?', '.'); d = dec(dec(C, k2), k1)
            ag = agree_at(d, train_positions()); out.write('%s %s %s %.3f\n' % (fname, name, v, ag)); best = max(best, (ag, '%s %s %s' % (fname, name, v)))
out.write('# meilleur : %.3f %s\n' % best)
