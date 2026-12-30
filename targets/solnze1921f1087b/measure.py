"""The one measurement made on each SOLNZE table, repeated from the files of this repository.

    python targets/solnze1921f1087b/measure.py          # the table of this message
    python targets/solnze1921f1087b/measure.py --all    # the three tables

Coverage = share of the decoded letters that fall inside Russian words (best division; words of 3 letters and more from
a frozen list, plus a closed list of short words), on the second half of each message, messages of one table pooled by
their decoded letters. No word crosses a hole. Controls: 200 tables of the same shape (100 with the ten rows permuted,
100 with row starts drawn at random; seed 1921). Pass = coverage >= 0.85 and >= best control + 0.30, fixed before the
decode. The word list is ../solnze1921no62/lexicon.txt. The same script stands in the nine folders.
"""
import json, random, sys
import replay as R

SETS = {'c2': ['solnze1921no62', 'solnze1921f0888a', 'solnze1921no156', 'solnze1921no215', 'solnze1921f0951b',
               'solnze1921f1087b'],
        'c3': ['solnze1921f1087a'], 'c4': ['solnze1921f0885a', 'solnze1921f0885b']}
TARGETS = R.HERE.parent
LONG = {w for w in (TARGETS / 'solnze1921no62/lexicon.txt').read_text(encoding='utf-8').splitlines() if w[:1] != '#'}
SHORT = set('а в и к о с у я бы во вы до ее же за из их ко ли мы на не ни но нр об он от по со то'.split())


def cells(rows):
    return {f'{i}{j}': rows[i][j] for i in range(10) for j in range(10)}


def controls(key, n=200):
    rnd, rows, abc, out = random.Random(1921), key['rows'], key['alphabet'], []
    while len(out) < n // 2:
        p = rows[:]; rnd.shuffle(p)
        if sum(a == b for a, b in zip(p, rows)) <= 1: out.append(cells(p))
    while len(out) < n:
        q = []
        for _ in range(10):
            s = rnd.randrange(len(abc)); run = (abc * 2)[s:s + 10]; q.append(run[-1] + run[:-1])
        if sum(a == b for a, b in zip(q, rows)) <= 1: out.append(cells(q))
    return out


def text(part, table):
    out = ''
    for g in part:
        v = {table[x] for x in R.suffixes(g)}
        out += v.pop() if len(v) == 1 else '?'
    return out


def coverage(t, words, shortest):
    best = [0] * (len(t) + 1)
    for i in range(1, len(t) + 1):
        best[i] = best[i - 1]
        for n in range(shortest, min(18, i) + 1):
            if t[i - n:i] in words: best[i] = max(best[i], best[i - n] + n)
    n = sum(c != '?' for c in t)
    return best[-1] / max(1, n), n


def pool(z):
    return sum(a * n for a, n in z) / sum(n for _, n in z)


def run(name):
    key = json.loads((TARGETS / f'solnze1921{name}/key.json').read_text(encoding='utf-8'))
    true, wrong = cells(key['rows']), controls(key)
    for label, words, shortest in (('coverage', LONG | SHORT, 1), ('words of 4 letters and more only (secondary)',
                                                                 {w for w in LONG if len(w) > 3}, 4)):
        got, null = [], [[] for _ in wrong]
        for folder in SETS[name]:
            g = R.groups(TARGETS / folder); half = g[len(g) // 2:]
            a = coverage(text(half, true), words, shortest); got.append(a)
            c = [coverage(text(half, t), words, shortest) for t in wrong]
            for x, y in zip(null, c): x.append(y)
            if shortest == 1:
                print(f'  {folder}: {a[1]} letters of {len(half)}, coverage {a[0]:.3f}, best control '
                      f'{max(x[0] for x in c):.3f}')
        q, p = pool(got), [pool(x) for x in null]
        print(f'{name} {label}: {q:.4f}; controls: best {max(p):.4f}, mean {sum(p) / len(p):.4f}; lead {q - max(p):.4f}')
        if shortest == 1:
            print(f'{name} criterion:', 'pass' if q >= .85 and q >= max(p) + .30 else 'FAIL')


if __name__ == '__main__':
    here = next(k for k, v in SETS.items() if R.HERE.name in v)
    for name in SETS if '--all' in sys.argv else [here]: run(name)
