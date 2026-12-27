# mesures159.py compter | mesurer : pages des pieces A, B, C, D ; appelle compter_jonctions.py (sans score) ou mesurer.py
import subprocess, sys
def m(ps): return [f'W159_{p}{x}' for p in ps.split() for x in ('', 'm')]
A = m('019D 020G 020D 021G 021D 022G 022D 023G 023D 024G 024D 025G 025D 026G 026D 027G 027D 028G 028D')
B = m('036D 037G 037D 038G 038D 039G')
C = m('053D 054G 054D')
D = m('033G 034G 042D 043D 047D 048G 048D 049D 050G')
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
    for n, p in (('A', A), ('B', B), ('C', C), ('D', D)): print('==', n); compte(p)
else:
    t = 0; M1 = []
    for q in compte(A):
        M1.append(q[0]); t = int(q[2])
        if t >= 100: break
    print('M1 pages', M1, 'jonctions', t)
    mesure('M1', M1, 100)
    for n, p in (('A', A), ('B', B), ('C', C), ('D', D)): mesure(n, p, 40)
