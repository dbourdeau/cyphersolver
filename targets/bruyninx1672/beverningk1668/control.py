"""Control on the three letters without decipherment: the letter runs under the table of ../key.tsv against the same runs
under 2,000 tables with the 24 letters in random order, and against the 23 other settings. Writes control.txt."""
import pathlib, random, statistics, sys
H = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in H.parents if (p / 'lang' / 'lm.py').exists())
sys.path[:0] = [str(H), str(ROOT)]
import decode
from lang import lm
M = lm.load('nl-modern')
runs = []
for d, _, items in decode.docs():
    if d not in ('1668-04-14', '1668-04-24', '1668-04-27'):
        continue
    run = []
    for kind, x in items + [('clear', '')]:
        if kind == 'word' and all(int(n) < 100 for n, *_ in x):
            run += [(s - 1 + (int(n) - 28) // 3) % 24 for n, s, *_ in x]
        elif run:
            runs.append(run); run = []


def score(table):
    texts = [''.join(table[i] for i in r) for r in runs]
    texts = [lm.norm(t, M.meta.get('scheme', 'modern'), spaces=False) for t in texts]
    return sum(M.score(t) for t in texts) / sum(max(1, len(t) - M.order + 1) for t in texts)


real = score(decode.A)
rng = random.Random(1668)
null = [score(''.join(rng.sample(decode.A, 24))) for _ in range(2000)]
shift = [score(decode.A[k:] + decode.A[:k]) for k in range(1, 24)]
m, sd = statistics.mean(null), statistics.stdev(null)
out = ['letter runs: ' + ' | '.join(''.join(decode.A[i] for i in r) for r in runs),
       'letters: %d; model nl-modern, mean log probability per letter' % sum(map(len, runs)),
       'table of the key: %.3f' % real,
       '2,000 random tables: mean %.3f, sd %.3f, best %.3f; z %.1f; as good or better: %d' % (m, sd, max(null), (real - m) / sd, sum(x >= real for x in null)),
       '23 wrong settings: best %.3f' % max(shift)]
(H / 'control.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out))
