"""Solver and control for f. 361r: simulated annealing over keys against a Greek model spelled by sound, on the text and on four shuffles of it.
Needs the MorphGNT text files (*-morphgnt.txt, github.com/morphgnt/sblgnt) in the working directory; the solver is research/sweep_2026-12-26_vatican_early/solve_vatgr308.py.
Result of 26 Dec 2026 (22 s a run): text -1.91, -1.94 (both begin with the letters of "biblos georgio"), -1.98, -1.99; shuffles -2.05, -2.12, -2.35, -2.35."""
import pathlib, random, sys
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]/'research'/'sweep_2026-12-26_vatican_early'))
from solve_vatgr308 import run, Pool
TEXT = 'abacdefgdhfbdrqghpdrhbdrpcgbklmdrpdrnlcb'
if __name__ == '__main__':
    J = [(TEXT, 1, k, 22) for k in (1, 2, 3, 4)]
    for k in range(4):
        r = random.Random(k); t = list(TEXT); r.shuffle(t); J.append((''.join(t), 1, 9 + k, 22))
    with Pool(8) as P:
        for j, r in zip(J, P.imap(run, J)): print('text   ' if j[0] == TEXT else 'shuffle', *['\n   %.2f %s' % x for x in r[:3]], flush=True)
