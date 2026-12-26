"""Build the whole letter table from ONE letter of the two and its clear text, by the block rule, and compare.

Rule: the numbers 1 to 168 are 48 runs of three consecutive numbers (each run one letter, each of the 24 letters twice) and 24 switch
numbers between the runs; the shift of the switch numbers goes up by one from each to the next (24 = 0). With the numbers one letter shows,
several tables satisfy that (2 from letter A, 66 from letter B), so three choices are fixed, made with the answer known: neighbouring runs never have the same letter, the letters of the runs go
forward through the alphabet in the smallest total number of steps, and the switch numbers stand in the fewest separate groups.

  python targets/keppel1728/derive_letters.py          the table from key_A.tsv alone and from key_B.tsv alone
  python targets/keppel1728/derive_letters.py --check  exits 1 unless both equal the letters and switches of key.tsv
"""
import collections, csv, itertools, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
AL, N = 'abcdefghiklmnopqrstuwxyz', 168


def rows(fn):
    with open(HERE / fn, encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'))


def seen(fn):
    r = rows(fn)
    return ({int(x['number']): int(x['value'].split()[1]) for x in r if x['section'] == 'switch'},
            {int(x['number']): x['value'] for x in r if x['section'] == 'letter' and int(x['number']) <= N})


def derive(fn):
    sw, let = seen(fn)
    sols = []

    def walk(n, rank, runs, s0):
        if n > N:
            if len(runs) == 48 and rank == 24:
                sols.append((s0, runs))
            return
        if len(runs) > 48 or rank > 24:
            return
        if n + 2 <= N and not any(k in sw for k in (n, n + 1, n + 2)):
            v = {let[k] for k in (n, n + 1, n + 2) if k in let}
            if len(v) <= 1:
                x = v.pop() if v else None
                if x is None or sum(r[1] == x for r in runs) < 2:
                    walk(n + 3, rank, runs + [(n, x)], s0)
        if n not in let:
            t = (sw[n] - rank) % 24 if n in sw else s0
            if s0 is None or t == s0:
                walk(n + 1, rank + 1, runs, t)

    walk(1, 0, [], None)
    best = {}
    for s0, runs in sols:
        ct = collections.Counter(x for _, x in runs if x)
        lack = [l for l in AL for _ in range(2 - ct[l])]
        unseen = [i for i, (_, x) in enumerate(runs) if x is None]
        for p in set(itertools.permutations(lack)):
            v = [x for _, x in runs]
            for i, l in zip(unseen, p):
                v[i] = l
            if any(a == b for a, b in zip(v, v[1:])):
                continue
            steps = sum((AL.index(b) - AL.index(a)) % 24 for a, b in zip(v, v[1:]))
            t = {k: l for (n, _), l in zip(runs, v) for k in (n, n + 1, n + 2)}
            free = [n for n in range(1, N + 1) if n not in t]
            t.update({n: (s0 + r) % 24 for r, n in enumerate(free)})
            best.setdefault((steps, sum(n - 1 not in free for n in free)), []).append(t)
    top = best[min(best)]
    assert len(top) == 1, 'not unique'
    return top[0]


if __name__ == '__main__':
    a, b = derive('key_A.tsv'), derive('key_B.tsv')
    sw, let = seen('key.tsv')
    ok = a == b == {**sw, **let}
    print('from letter A alone and from letter B alone the same table:', a == b)
    print('and it is the table of key.tsv:', ok)
    if '--check' not in sys.argv:
        for n in range(1, N + 1):
            print(n, a[n] if isinstance(a[n], str) else 'switch, shift %d' % a[n])
    sys.exit(0 if ok else 1)
