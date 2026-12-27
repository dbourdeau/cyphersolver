"""Controls for the match of the Kwadrat table: python targets/kwadrat1921no1445/control.py
1. The 63 values of key.tsv dealt anew 5,000 times. 2. The same table with the six figures of each group taken in all
720 orders. Score: the Russian three-letter model of targets/kwadrat1921rowne257/control.py (built from the NOTES of
other targets, so the figures move a little when those change)."""
import importlib.util, itertools, pathlib, random, statistics, sys
H = pathlib.Path(__file__).resolve().parent
sib = H.parent/'kwadrat1921rowne257'
sys.path.insert(0, str(sib))
spec = importlib.util.spec_from_file_location('sib', sib/'control.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
if len(sys.argv) > 1: m.REPO = sys.argv[1]
_, _, _, c3, c2 = m.load_disjoint_model()
key = {r.split('\t')[0]: r.split('\t')[1] for r in (H/'key.tsv').read_text(encoding='utf8').splitlines()[1:] if r}
G = [list(map(int, g)) for l in (H/'transcription.txt').read_text(encoding='utf8').splitlines() if l and l[0] not in '#[' for g in l.split()]
def pairs(order):
    P = []
    for g in G:
        a, b, c, d, e, f = (g[i] for i in order)
        P += [f'{(b-a) % 10}{(c-f) % 10}', f'{(d-a) % 10}{(e-f) % 10}']
    return P
score = lambda k, P: m.score_3gram(''.join(k.get(p, '') for p in P), c3, c2)
P = pairs(range(6)); real = score(key, P); cov = sum(p in key for p in P)
print(f'table as published: {cov} of {len(P)} pairs, score {real:.3f}')
r = random.Random(6982); ks, vs = list(key), list(key.values()); null = []
for _ in range(5000):
    r.shuffle(vs); null.append(score(dict(zip(ks, vs)), P))
mu, sd = statistics.mean(null), statistics.pstdev(null)
print(f'values dealt anew: mean {mu:.3f}, sd {sd:.3f}, z {(real-mu)/sd:.1f}, as good or better {sum(x >= real for x in null)} of 5000')
R = [(sum(p in key for p in Q), score(key, Q)) for Q in map(pairs, itertools.permutations(range(6)))]
print(f'720 orders of the figures: mean cover {statistics.mean(c for c, _ in R):.1f}, orders covering as much {sum(c >= cov for c, _ in R)}, scoring as well {sum(s >= real for _, s in R)}')
