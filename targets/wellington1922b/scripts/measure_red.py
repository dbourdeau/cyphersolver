"""Red letter runs of L5 (DCXXI.7.657.2), PROTOCOL.md part B. Usage:
  python3 -I scripts/measure_red.py scripts GROUPS SLIPS RUNIDS(comma list or 'heldout') [a,b,c]
Hypothesis H_red: plain = cipher shifted back by 4,3,2,4,3,2,... in the 27-letter alphabet A-N, Ñ, O-Z, the cycle
starting at the first letter of each red run and running on through the run (a space inside a run is skipped).
Score R1 = sum over runs of the letters matched (difflib matching blocks) against the best single line of the
DCXXI.7.657.2 slips (.0001-.0003, letters only) / total letters of the runs. Controls: every other triple of shifts
(0-26)^3, same score. A sign with a doubt mark is taken at its first reading."""
import sys, difflib, itertools
sys.path.insert(0, sys.argv[1])
from signs import load, signs, norm_plain
AL = 'ABCDEFGHIJKLMNÑOPQRSTUVWXYZ'
TRAIN = {'L5.26', 'L5.27', 'L5.28', 'L5.29'}
runs = [(r[0], [s for s in signs(r[4]) if s in AL]) for r in load(sys.argv[2]) if r[0].startswith('L5.') and 'red' in r[5].lower()]
if sys.argv[4] == 'heldout': runs = [x for x in runs if x[0] not in TRAIN]
else: ids = set(sys.argv[4].split(',')); runs = [x for x in runs if x[0] in ids]
lines = [norm_plain(r[2]) for r in load(sys.argv[3]) if r[0].startswith('DCXXI.7.657.2')]
lines = [l for l in lines if l]
def dec(run, k): return ''.join(AL[(AL.index(c) - k[i % 3]) % 27] for i, c in enumerate(run))
def score(k, detail=False):
    tot = 0; out = []
    for rid, run in runs:
        d = dec(run, k); best = (0, '')
        for l in lines:
            m = sum(b.size for b in difflib.SequenceMatcher(None, d, l, autojunk=False).get_matching_blocks())
            if m > best[0]: best = (m, l)
        tot += best[0]; out.append((rid, d, best[1], best[0], len(d)))
    n = sum(len(r) for _, r in runs)
    return (tot / n, out) if detail else tot / n
H = tuple(int(x) for x in sys.argv[5].split(',')) if len(sys.argv) > 5 else (4, 3, 2)
r1, det = score(H, True)
ctrl = sorted(((score(k), k) for k in itertools.product(range(27), repeat=3) if k != H), reverse=True)
print(f'runs {len(runs)}, letters {sum(len(r) for _, r in runs)}; R1 {r1:.3f} for shifts {H}')
print('best controls:', [(round(s, 3), k) for s, k in ctrl[:5]])
print(f'PASS {r1 >= 0.50 and r1 > ctrl[0][0]} (rule: R1 >= 0.50 and R1 above every other triple)')
for rid, d, l, m, n in det: print(f'{rid}\t{d}\tbest line {l}\t{m}/{n}')
