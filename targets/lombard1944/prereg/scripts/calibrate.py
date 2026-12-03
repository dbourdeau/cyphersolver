# Calibration (apres gel) : puissance de beam sur chiffres synthetiques faits du clair reel. Ne lit pas le chiffre reel.
#   usage : calibrate.py MODELE(V320|VGAP) N seed procs  -> ../calibration/calib_<MODELE>.txt
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *; from synth import make; from runlib import many, parse
model, N, seed, procs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
gap = 1 if model == 'VGAP' else 0
rnd = random.Random(seed); cases = [(rnd.randint(5, 50), rnd.randint(5, 50), rnd.randrange(10**9)) for _ in range(N)]
data = {}
for k1, k2, s in cases: data[(k1, k2, s)] = make(k1, k2, gap, s)
jobs = [(data[c][0], train_plain(), c[0], c[1], 2000, 1) for c in cases]
out = open(os.path.join(BASE, 'calibration', 'calib_%s.txt' % model), 'w')
out.write('# modele %s, %d cas, graine %d ; colonnes : k1 k2 K2_exact lcs_train trouve(lcs>=0.85) accord_aligne_train\n' % (model, N, seed))
for job, line in many(jobs, procs):
    k1, k2 = job[2], job[3]; c = [x for x in cases if x[0] == k1 and x[1] == k2 and data[x][0] == job[0]][0]
    C, K1, K2 = data[c]; r = parse(line)
    d = dec(dec(C.replace('?', '.'), r['K2']), r['K1'])
    out.write('%d %d %s %.3f %s %.3f\n' % (k1, k2, 'exact' if r['K2'] == K2 else 'faux', r['lcs'], 'OUI' if r['lcs'] >= 0.85 else 'non', agree_at(d, train_positions())))
    out.flush()
