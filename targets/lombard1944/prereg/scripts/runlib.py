# Lancement parallele de beam ; ecrit une ligne par couple (k1,k2).
import os, subprocess, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__)); BIN = os.path.join(HERE, 'beam')
def one(C, P, k1, k2, B=2000, seed=None, extra=()):
    seed = seed if seed is not None else k1 * 100 + k2
    r = subprocess.run(['nice', '-n', '15', BIN, C, P, str(k1), str(k2), str(B), str(seed), *extra], capture_output=True, text=True)
    return r.stdout.strip()
def parse(line):
    head, k2s, k1s = line.split('|'); h = head.split()
    return dict(k1=int(h[0]), k2=int(h[1]), beam=int(h[2]), seg=float(h[3]), lcs=float(h[4]),
                K2=list(map(int, k2s.split())), K1=list(map(int, k1s.split())))
def many(jobs, procs=4):
    with cf.ThreadPoolExecutor(procs) as ex:
        futs = {ex.submit(one, *j): j for j in jobs}
        for f in cf.as_completed(futs): yield futs[f], f.result()
