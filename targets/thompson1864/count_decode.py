"""Sheets 1-4 read by the key and the count together, with no language model and no sense.

Every sign says its clear letter twice: once by cipher letter + number (key.tsv), once by the count, since the number is
how often that clear letter has been used. A slip breaks one half; the other half, and the next use of each letter
(which shows whether a use is missing), say what the letter was. A beam search finds the cheapest history of the 26 counts.

python count_decode.py            write work/count_decode.tsv and print the comparison with the reading
python count_decode.py --control  spoil sound signs at random and see how many come back; and the count shuffled
"""
import collections, math, multiprocessing, os, random, sys
import numpy as np

from decode import A, HERE, groups, idle, joined, key, letter, number, start, table

K = key()
INV = {s: c for c, s in K.items()}
P = dict(letter=.03 / 25, number=.02 / 25, jump=.015 / 25, both=.001 / 625, null=.001, reset=.001)
POOL = max(1, (os.cpu_count() or 2) - 1)
ALPHA, WHY = np.arange(26, dtype=np.int16), ('key', 'jump', 'letter', 'number', 'both', 'idle')
WIDTH, LIMIT = 3000, 5
COST = {k: -math.log(v) for k, v in P.items()}


def due_sign(p, d):
    """Cipher letter that stands for clear letter p (0-25) at its count d."""
    return INV[(p - d) % 26]


def step(beam, sign, cost, width, ban=None, reset=True):
    """One sign further. beam = (costs, states); returns the new beam, the parent, letter and reason of each entry."""
    g, st = beam
    c, n, cap = sign
    parent = np.arange(len(g))
    if reset:   # every count may start again at 0
        g, st, parent = np.append(g, g[0] + cost['reset']), np.vstack([st, np.zeros((1, 26), np.int8)]), np.append(parent, -1)
    x = np.full((len(g), 27), cost['both'])
    why = np.full((len(g), 27), 4, np.int8)
    if c != '?':
        m = (ALPHA - st) % 26 == K[c]
        x[:, :26][m], why[:, :26][m] = cost['number'], 3
    if n is not None:
        m = st == n
        x[:, :26][m], why[:, :26][m] = cost['letter'], 2
        if c != '?':
            own = (n + K[c]) % 26
            fits = st[:, own] == n
            x[:, own], why[:, own] = np.where(fits, 0, cost['jump']), np.where(fits, 0, 1)
    x[:, 26], why[:, 26] = cost['null'] if cap else np.inf, 5   # only a capital can be idle
    if ban is not None:
        x[:, ban] = np.inf
    tot = (g[:, None] + x).ravel()
    pick = np.argpartition(tot, width * 3)[:width * 3] if len(tot) > width * 3 else np.arange(len(tot))
    pick = pick[np.argsort(tot[pick], kind='stable')]
    pick = pick[np.isfinite(tot[pick])]
    row, p = pick // 27, pick % 27
    s2 = st[row].copy()
    real = p < 26
    jumped = why[row, p] == 1
    val = s2[np.arange(len(p)), np.minimum(p, 25)]
    val = np.where(jumped, -1 if n is None else n, val)
    s2[np.arange(len(p))[real], p[real]] = ((val + 1) % 26)[real]
    _, first = np.unique(s2.view('V26').ravel(), return_index=True)   # the cheapest way to each state
    first = np.sort(first)[:width]
    return (tot[pick][first], s2[first]), (parent[row][first], p[first], why[row, p][first])


def search(signs, width=WIDTH, ban=None, begin=0, beam=None, keep=False, cost=COST):
    """Cheapest history from sign number begin on. ban = (position, letter): a choice not allowed there."""
    beam = beam or (np.zeros(1), np.zeros((1, 26), np.int8))
    back, beams = [], []
    for i in range(begin, len(signs)):
        if keep:
            beams.append(beam)
        beam, b = step(beam, signs[i], cost, width, ban[1] if ban and ban[0] == i else None, i > 0)
        if keep:
            back.append(b)
    if not keep:
        return beam[0][0]
    out, resets, j = [], [], 0
    for i in range(len(back) - 1, -1, -1):
        par, p, why = (int(v[j]) for v in back[i])
        out.append((None if p == 26 else p, WHY[why]))
        if par == -1:
            resets.append(i)
            par = 0
        j = par
    return beam[0][0], out[::-1], resets, beams


def new_part():
    """The groups of each word of sheets 1-4 before the known part, the signs, and the word each sign is in."""
    gs = groups()
    words = joined([g for _, g in gs[:start(gs)]])
    signs, at = [], []
    for w, j in enumerate(words):
        for t in (t for g in j for t in g if not idle(t)):
            signs.append((t[0].lower(), number(t), t[0].isupper()))
            at.append(w)
    # The count holds through the first four words of the known part ("we again urge the"); their signs, not their
    # clear text, are added so that the last uses of a letter on sheet 4 have something after them.
    tail = [(t[0].lower(), number(t), t[0].isupper()) for _, g in gs[start(gs):start(gs) + 4] for t in g if not idle(t)]
    return words, signs, at, tail


def _left(a):
    full, i, g, beam = a
    x = [(search(full, ban=(i, [q for q in range(27) if q != p]), begin=i, beam=beam) - g, p) for p in range(26)]
    return ' '.join(A[p] for c, p in sorted(x) if c < LIMIT)


def left(signs, tail, idx, pool):
    """For the signs the count leaves open: every letter whose best history is less than LIMIT dearer than the cheapest."""
    full = signs + tail
    g, _, _, beams = search(full, keep=True)
    return dict(zip(idx, pool.map(_left, [(full, i, g, beams[i]) for i in idx])))


def _margin(a):
    signs, i, p, g, beam, cost = a
    return search(signs, ban=(i, 26 if p is None else p), begin=i, beam=beam, cost=cost) - g


def decide(signs, tail, pool, cost=COST):
    """[(letter, why, margin)] for every sign, and the resets. The margin is how much dearer the best history
    with any other letter there is; it is worked out where the sign as written does not simply fit (else None)."""
    full = signs + tail
    g, path, resets, beams = search(full, keep=True, cost=cost)
    path = path[:len(signs)]
    todo = [i for i, (p, why) in enumerate(path) if why != 'key']
    m = dict(zip(todo, pool.map(_margin, [(full, i, path[i][0], g, beams[i], cost) for i in todo])))
    return [(p, why, m.get(i)) for i, (p, why) in enumerate(path)], resets


def truth(signs, at):
    """The letter the reading has for every sign (None = nothing)."""
    want, out = [r[4] for r in table() if r[0].startswith('new')], []
    for w, word in enumerate(want):
        n = at.count(w)
        word = 'tousands' if word == 'thousands' else word
        out += [None] * (n - len(word)) + [A.index(x) for x in word]
    return want, out


def output(signs, d):
    """The letters: what the key gives for the sign as written, unless the count decides for another by LIMIT or more."""
    o = []
    for (c, n, _), (p, _, m) in zip(signs, d):
        own = '?' if n is None else A[(n + K[c]) % 26]
        o.append(own if m is None or m < LIMIT else '' if p is None else A[p])
    return o


def control(pool, runs=20, slips=50, seed=1864):
    """Mend the slips by the reading, spoil as many sound signs at random, and see what comes back."""
    words, signs, at, tail = new_part()
    _, tr = truth(signs, at)
    rnd, st, base, sound = random.Random(seed), [0] * 26, [], []
    again = next(j for j, w in enumerate(at) if table()[w][4] == 'thesame')
    for i, ((c, n, cap), p) in enumerate(zip(signs, tr)):
        if i == again:
            st = [0] * 26
        if p is not None and (n is None or (n + K[c]) % 26 != p):
            c, n = due_sign(p, st[p]), st[p]
        elif p is not None:
            sound.append(i)
        if p is not None:
            st[p] = (n + 1) % 26
        base.append((c, n, cap))
    n = collections.Counter()
    for _ in range(runs):
        s, bad = list(base), set(rnd.sample(sound, slips))
        for i in bad:
            c, k, cap = s[i]
            if rnd.random() < 31 / 49:   # letters and numbers as often as in work/slips.tsv
                c = rnd.choice([x for x in K if x != c])
            else:
                k = rnd.choice([x for x in range(26) if x != k])
            s[i] = (c, k, cap)
        d, _ = decide(s, tail, pool)
        for i, (o, (p, _, m), t) in enumerate(zip(output(s, d), d, tr)):
            kind = 'spoilt' if i in bad else 'sound'
            n[kind, 'right' if o == ('' if t is None else A[t]) else 'changed wrongly' if m is not None and m >= LIMIT else 'left as written'] += 1
    return n


def main(pool):
    if '--control' in sys.argv:
        for k, v in sorted(control(pool).items()):
            print(*k, v)
        return
    words, signs, at, tail = new_part()
    want, tr = truth(signs, at)
    rnd = random.Random(1864)
    if '--costs' in sys.argv:   # does the outcome hang on the costs?
        for _ in range(20):
            c = {k: v + rnd.uniform(-1.5, 1.5) for k, v in COST.items()}
            show(words, signs, at, want, decide(signs, tail, pool, c))
    else:
        d = decide(signs, tail, pool)
        show(words, signs, at, want, d, left(signs, tail, [i for i, x in enumerate(d[0]) if x[2] is not None and x[2] < LIMIT], pool))


def show(words, signs, at, want, dd, open_=None):
    d, resets = dd
    o, got = output(signs, d), [''] * len(words)
    for x, w in zip(o, at):
        got[w] += x
    plain = [r[3].replace(' ', '') for r in table()][:len(words)]
    miss = [f'{g} ({w})' for g, w in zip(got, want) if g != w and (g, w) != ('tousands', 'thousands')]
    print(f"{len(want) - len(miss) - 1} of {len(want)} words as read; the counts start again at {[want[at[i]] for i in resets]}; not: {', '.join(miss)}, tousands (thousands)")
    if open_ is None:
        return
    rows = ['# Sheets 1-4 before the known part: every sign that is not simply the next in the count of the letter it gives, and what key and count together make of it. Written by count_decode.py; no language model, no sense.',
            f'# margin = how much dearer (natural log units) the best history with another letter is. From {LIMIT} on the count decides; below it the letter of the key stands, and "letters left" has every letter within that margin.',
            'word\tsign\tkey gives\tcheapest letter\tslip in\tmargin\tletters left\toutput\tword with key and count\tword of the reading']
    for i, ((c, n, _), (p, why, m)) in enumerate(zip(signs, d)):
        if m is not None:
            rows.append('\t'.join([str(at[i] + 1), c + ('?' if n is None else str(n)), '?' if n is None else A[(n + K[c]) % 26], '-' if p is None else A[p], why, f'{m:.1f}', open_.get(i, '') , o[i] or '-', got[at[i]], want[at[i]]]))
    with open(os.path.join(HERE, 'work/count_decode.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(rows) + '\n')


if __name__ == '__main__':
    with multiprocessing.Pool(POOL) as pool:
        main(pool)
