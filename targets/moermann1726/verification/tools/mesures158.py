# mesures158.py compter | mesurer : pages des pieces A, B, C ; appelle compter_jonctions.py (sans score) ou mesurer.py
import subprocess, sys
def pages(a, b):
    return [f'W158_{i:03d}{z}{m}' for i in range(a, b + 1) for z in 'GD' for m in ('', 'm')]
A = ['W158_019D', 'W158_019Dm'] + pages(20, 46)
B = ['W158_051D', 'W158_051Dm'] + pages(52, 65) + ['W158_066G', 'W158_066Gm']
C = ['W158_074D', 'W158_074Dm', 'W158_075G', 'W158_075Gm']
PY = [sys.executable, '-B']
def compte(p):
    r = subprocess.run(PY + ['outils/compter_jonctions.py', 'corpus/cle-S.tsv'] + p, capture_output=True, text=True)
    print(r.stdout, r.stderr[-800:]); return [x.split() for x in r.stdout.split(';') if len(x.split()) == 3]
def mesure(nom, p, mini):
    for co in ('corpus/corpus-de-pg55171.txt', 'corpus/corpus-fr.txt'):
        for cl in ('corpus/cle-S.tsv', 'corpus/cle-T.tsv'):
            r = subprocess.run(PY + ['outils/mesurer.py', co, str(mini), cl] + p, capture_output=True, text=True)
            for l in (r.stdout + r.stderr[-800:]).splitlines(): print(nom, l, flush=True)
if sys.argv[1] == 'compter':
    for n, p in (('A', A), ('B', B), ('C', C)): print('==', n); compte(p)
else:
    t = 0; M1 = []
    for q in compte(A):
        M1.append(q[0]); t = int(q[2])
        if t >= 100: break
    print('M1 pages', M1, 'jonctions', t)
    mesure('M1', M1, 100); mesure('A', A, 40); mesure('B', B, 40); mesure('C', C, 40)
