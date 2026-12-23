"""Is the reading of the letter of 26 July 1864 forced? A search with no claimed value given to it.

Each of the 15 cipher words (the two open ones are left out) takes any listed word of its length; one sign has one letter,
one letter may have many signs. Fillings are scored by word frequency and, in the second run, also by the clear words and
cipher words beside them. The best BEAM fillings are kept at each step, so the search is not exhaustive.

    python controls/solve.py [BEAM]      needs lex.json (build_lex.py); BEAM 100000 as in NOTES.md
"""
import collections, csv, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, 'lex.json')) as f:
    D = json.load(f)
LEX, N, BG = D['lex'], D['N'], {(a, b): n for a, b, n in D['bg']}
with open(os.path.join(HERE, '..', 'decryption_1864-07-26.tsv'), encoding='utf-8') as f:
    ROWS = list(csv.DictReader(f, delimiter='\t'))
OPEN = ('W6', 'W17')
CLAIM = {'W' + r['word']: r['reading'].replace('[', '').replace(']', '') for r in ROWS}
WORDS = [('W' + r['word'], r['signs'].split()) for r in ROWS]
CLAIM = {k: v for k, v in CLAIM.items() if k not in OPEN}
USE = [(k, g) for k, g in WORDS if k in CLAIM]
# the word before and the word after; W.. is a cipher word
NB = dict(W1=('a', 'no'), W2=('gobiernos', 'W3'), W3=('W2', 'W4'), W4=('W3', 'con'), W5=('mucho', 'a'),
          W7=(None, 'empezando'), W8=('el', 'cuando'), W9=('aquel', 'W10'), W10=('W9', 'W11'), W11=('W10', 'a'),
          W12=('sus', 'W13'), W13=('W12', 'W14'), W14=('W13', 'W15'), W15=('W14', 'W16'), W16=('W15', None))
BYLEN = collections.defaultdict(list)
for w, n in LEX.items():
    BYLEN[len(w)].append((math.log(n / N), w))
for v in BYLEN.values():
    v.sort(reverse=True)


def pair(a, b):
    """log of P(b after a) / P(b), smoothed; 0 when either word is not listed."""
    if a not in LEX or b not in LEX:
        return 0.0
    return math.log((0.7 * BG.get((a, b), 0) / LEX[a] + 0.3 * LEX[b] / N) / (LEX[b] / N))


def order(words):
    """Start with the word whose signs recur most, then always the word with most signs already met."""
    left, seen, out = dict(words), set(), []
    count = collections.Counter(s for _, g in words for s in set(g))
    while left:
        if out:
            k = max(left, key=lambda k: (sum(s in seen for s in left[k]) / len(left[k]), len(left[k])))
        else:
            k = max(left, key=lambda k: (sum(count[s] > 1 for s in left[k]), len(left[k])))
        g = left.pop(k)
        out.append((k, g))
        seen.update(g)
    return out


def solve(words, beam, context, nb):
    state = [(0.0, {}, {})]
    for k, g in order(words):
        bucket, new = collections.defaultdict(list), []
        for i, (_, m, _) in enumerate(state):
            bucket[tuple(m.get(s) for s in g)].append(i)
        rep = [(i, g.index(s)) for i, s in enumerate(g) if g.index(s) < i]
        for known, idx in bucket.items():
            fits = [(lp, w) for lp, w in BYLEN[len(g)]
                    if all(x is None or x == y for x, y in zip(known, w)) and all(w[i] == w[j] for i, j in rep)]
            for i in idx:
                score, _, chosen = state[i]
                for lp, w in fits[:4000]:
                    e = 0
                    if context:
                        a, b = (chosen.get(x) if x and x[0] == 'W' else x for x in nb[k])
                        e = (pair(a, w) if a else 0) + (pair(w, b) if b else 0)
                    new.append((score + lp + e, i, w))
            if len(new) > 3_000_000:
                new.sort(key=lambda x: -x[0])
                del new[beam:]
        new.sort(key=lambda x: -x[0])
        state = [(sc, {**state[i][1], **dict(zip(g, w))}, {**state[i][2], k: w}) for sc, i, w in new[:beam]]
        if not state:
            break
    return state


if __name__ == '__main__':
    beam = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    for context in (0, 1):
        st = solve(USE, beam, context, NB)
        rank = [i + 1 for i, x in enumerate(st) if x[2] == CLAIM]
        print('with' if context else 'without', 'the neighbouring words: the reading is number', rank, 'of', len(st), 'fillings kept')
        for sc, _, ch in st[:8]:
            print(f'  {sc:.1f}', ' '.join(ch[k] for k in CLAIM))
