# Blind re-run of the f.115r solve, with and without the clear words of the page as context.
import sys, random, run
path = sys.argv[1]; use_clear = sys.argv[2] == 'clear'; R = int(sys.argv[3]); seed = int(sys.argv[4])
st = run.parse(path, use_clear=use_clear)
sols = run.solve(st, R=R, I=400000, seed=seed, T0=3.0, beta=2.0)
print('mode', sys.argv[2], 'restarts', R, 'seed', seed)
for sc, key in sols[:3]:
    print(round(sc, 1), ' '.join(f'{k}={v}' for k, v in sorted(key.items())))
    print(run.render(st, key)); print()
