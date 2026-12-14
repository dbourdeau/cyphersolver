"""K controls as the plan states (shuffles through the keyword test, seeds 9000-9019). Written after the freeze to run them.
Usage: python3 kcontrols.py MSGKEY SEED [SEED ...]"""
import sys, random, run_pf
M = run_pf.msgs(); k = sys.argv[1]
for seed in sys.argv[2:]:
    cts = M[k]; l = list(''.join(cts)); random.Random(int(seed)).shuffle(l); sh = ''.join(l)
    parts = []; p = 0
    for c in cts: parts.append(sh[p:p+len(c)]); p += len(c)
    (s1, w1), (s2, w2) = run_pf.kw_test(parts)
    print('null', k, seed, '%.3f' % max(s1, s2), w2, flush=True)
