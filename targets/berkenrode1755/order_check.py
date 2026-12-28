"""Check that key.tsv is a one-part code: within each mark, values sorted by number fall in alphabetical order.

    python order_check.py            print the table, for the 380 values of #4457 and for the whole key.tsv
    python order_check.py --check    exit 1 unless bar and tilde give the figures in NOTES.md (both tables)

The check was suggested in Brice Dudout's review of this pull request (27 Dec 2026). For each mark, the values of
key.tsv are put in order of number, and the score is the longest run of them, not necessarily adjacent, that is in
alphabetical order (the longest non-decreasing subsequence; equal values, homophones of one word, may stand together).
A one-part code gives nearly all of them; values dealt out at random gives few. Baseline: the same values shuffled
among the same numbers within the mark, 1,000 times (seed 1755). Values are compared lower case, first alternative
only, with brackets, hyphens and spaces dropped and ij written y (the code sorts ij as y, NOTES.md).

Groups are written mark + number (key.tsv header): n, b, t, c, v, d, s are letters before the number; a leading 1, 2
or 3 is the number of strokes and the rest is the number (1791 = one stroke, 791; 25 = two strokes, 5).
Reported twice: all values, and only 3-figure numbers (100-999), which is the reading the review's figures use.
Standard library only.
"""
import bisect
import random
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
NAMES = {'n': 'no mark', '1': 'one stroke', '2': 'two strokes', '3': 'three strokes', 'b': 'bar', 't': 'tilde',
         'c': 'caret', 'v': 'caron', 'd': 'two dots', 's': 'struck figure'}
EXPECT = {'b': (36, 35), 't': (26, 25)}   # 3-figure numbers: (values, in order), the 380 values of #4457
EXPECT_ALL = {'b': (74, 66), 't': (63, 58)}   # the same, all 784 values of key.tsv (28 Dec 2026)
FIRST = 'Andrew Beling, #4457'           # source column of the 380 values of #4457 (three corrected 27 Dec 2026)
SHUFFLES, SEED = 1000, 1755


def entries(first_only=False):
    by = defaultdict(list)
    for line in (HERE / 'key.tsv').read_text(encoding='utf8').splitlines():
        if line.startswith('#') or line.startswith('group\t') or not line.strip():
            continue
        f = line.split('\t')
        g, v = f[:2]
        if first_only and not (len(f) > 3 and f[3].startswith(FIRST)):
            continue
        mark, num = (g[0], int(g[1:]))
        by[mark].append((num, v))
    return by


def norm(v):
    v = v.lower().split('/')[0]
    for a in '()- ':
        v = v.replace(a, '')
    return v.replace('ij', 'y')


def lnds(seq):
    tails = []
    for x in seq:
        i = bisect.bisect_right(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


def score(items, rng):
    vals = [norm(v) for _, v in sorted(items)]
    base = []
    for _ in range(SHUFFLES):
        s = vals[:]
        rng.shuffle(s)
        base.append(lnds(s))
    return len(vals), lnds(vals), sum(base) / len(base), max(base)


def main(first_only):
    by = entries(first_only)
    rng = random.Random(SEED)
    got = {}
    print('the 380 values of #4457' if first_only else 'all values of key.tsv')
    print('mark            | all values: n, in order, shuffled mean, max | 3-figure numbers only: same')
    for m in ['n', '1', '2', '3', 'b', 't', 'c', 'v', 'd', 's']:
        a = score(by[m], rng)
        f = score([x for x in by[m] if 100 <= x[0] <= 999], rng)
        got[m] = f[:2]
        print(f'{NAMES[m]:15} | {a[0]:3} {a[1]:3} {a[2]:5.1f} {a[3]:3}                          '
              f'| {f[0]:3} {f[1]:3} {f[2]:5.1f} {f[3]:3}')
    return got


if __name__ == '__main__':
    got, got_all = main(True), main(False)
    if '--check' in sys.argv:
        ok = all(got[m] == EXPECT[m] for m in EXPECT) and all(got_all[m] == EXPECT_ALL[m] for m in EXPECT_ALL)
        print('bar and tilde as in NOTES.md:', ok)
        sys.exit(0 if ok else 1)
