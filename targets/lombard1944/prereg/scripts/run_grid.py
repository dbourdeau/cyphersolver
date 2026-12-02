# Balayage reel (apres gel) : beam sur le chiffre reel, variante V320 ou VGAP, k1,k2 dans [KMIN, KMAX].
#   usage : run_grid.py VARIANTE KMIN KMAX procs -> ../mesure/grid_<VARIANTE>.txt (reprise possible : couples deja faits sautes)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from runlib import many
v, a, b, procs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
path = os.path.join(BASE, 'mesure', 'grid_%s.txt' % v); done = set()
if os.path.exists(path):
    for l in open(path):
        if l[0] != '#': x = l.split(); done.add((int(x[0]), int(x[1])))
C = variant(v); P = train_plain()
jobs = [(C, P, k1, k2) for k1 in range(a, b + 1) for k2 in range(a, b + 1) if (k1, k2) not in done]
out = open(path, 'a')
if not done: out.write('# variante %s ; k1 k2 beam seg lcs | K2 | K1\n' % v)
for job, line in many(jobs, procs): out.write(line + '\n'); out.flush()
