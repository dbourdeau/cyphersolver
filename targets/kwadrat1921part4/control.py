"""Chance-fit test: python targets/kwadrat1921part4/control.py
Score: the Russian three-letter model of targets/kwadrat1921rowne257/control.py (built from the NOTES of other targets, no
Kwadrat folder, so the figures move a little when those change). For each text: 1. the values of key.tsv dealt anew over
the same pairs, 2,000 times; 2. the six figures of every group taken in all 720 orders."""
import importlib.util, itertools, pathlib, random, re, statistics, sys
H = pathlib.Path(__file__).resolve().parent
sib = H.parent/'kwadrat1921rowne257'
sys.path[:0] = [str(H), str(sib)]
import decode
spec = importlib.util.spec_from_file_location('sib', sib/'control.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
_, _, _, c3, c2 = m.load_disjoint_model()
key = decode.key
for t in decode.T:
    G = [g for l in decode.groups(t) for g in l if re.fullmatch(r'\d{6}', g)]
    P = [p for g in G for p in decode.pairs(g)]
    score = lambda k, Q: m.score_3gram(''.join(k.get(p, '') for p in Q), c3, c2)
    real = score(key, P); r = random.Random(1921); ks, vs = list(key), list(key.values()); null = []
    for _ in range(2000):
        r.shuffle(vs); null.append(score(dict(zip(ks, vs)), P))
    mu, sd = statistics.mean(null), statistics.pstdev(null)
    O = [score(key, [p for g in G for p in decode.pairs([g[i] for i in o])]) for o in itertools.permutations(range(6))]
    print(f'{t}: score {real:.2f}; values dealt anew mean {mu:.2f}, best {max(null):.2f}, z {(real-mu)/sd:.1f}, as good {sum(x >= real for x in null)} of 2000; '
          f'other orders of the figures as good {sum(x >= real for x in O)-1} of 719')
