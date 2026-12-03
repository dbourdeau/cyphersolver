# Temoins de recherche (apres gel) : beam lance sur 20 permutations aleatoires du chiffre reel (V320) :
# distribution de l'accord LCS d'entrainement quand il n'y a PAS de solution. -> ../mesure/null_shuffle.txt
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from runlib import many, parse
rnd = random.Random(1944); jobs = []
for i in range(20):
    c = list(variant('V320')); rnd.shuffle(c); k1, k2 = rnd.randint(5, 50), rnd.randint(5, 50)
    jobs.append((''.join(c), train_plain(), k1, k2, 2000, 1))
out = open(os.path.join(BASE, 'mesure', 'null_shuffle.txt'), 'w'); out.write('# k1 k2 beam seg lcs (chiffre reel melange)\n')
for job, line in many(jobs, int(sys.argv[1]) if len(sys.argv) > 1 else 4):
    r = parse(line); out.write('%d %d %d %.3f %.3f\n' % (r['k1'], r['k2'], r['beam'], r['seg'], r['lcs'])); out.flush()
