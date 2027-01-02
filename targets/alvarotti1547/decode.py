"""Check the package: every figure of the transcriptions is used once and in order in words_626.tsv / words_627.tsv, and
each word marked exact is what key.tsv gives. Then count. Does not use align.py.  python3 decode.py --check"""
import itertools, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))


def rows(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return [l.rstrip('\n') for l in f if l.strip() and not l.startswith('#')]


KEY = {r.split('\t')[0]: r.split('\t')[1].split('/') for r in rows('key.tsv')[1:]}


def words(copy):
    return [dict(zip(('no', 'line', 'signs', 'reading', 'status'), r.split('\t'))) for r in rows(f'words_{copy}.tsv')[1:]]


def signs(w):
    return [] if w['signs'] == '-' else w['signs'].split()


def figures(copy):
    """(figures allowed, doubtful) for every place of the transcription; marks are left out here"""
    s = ''.join(l.split(' ', 2)[2] for l in rows(f'transcription_{copy}.txt'))
    return [(re.findall(r'[\dx]', m[1]), m[1][0] in '{[' or bool(m[2]))
            for m in re.finditer(r'(\{[^}]*\}|\d|\[x\])[\^=]*(\??)', s)]


def gives(w):
    """is the word, letter for letter, one of the strings that the key gives for its signs?"""
    r = w['reading'].replace('_', '')
    us = signs(w)
    return bool(us) and '[' not in r and all(u in KEY for u in us) and \
        any(''.join(c) == r for c in itertools.product(*(KEY[u] for u in us)))


def count(copy):
    F, i, n = figures(copy), 0, {'exact': 0, 'doubtful figure': 0, 'no': 0}
    for w in words(copy):
        doubt = False
        for d in re.findall(r'[\dx]', w['signs']):
            assert d in F[i][0], (copy, w, F[i])
            doubt |= F[i][1]
            i += 1
        s = 'no' if not gives(w) else 'doubtful figure' if doubt else 'exact'
        assert s == w['status'], (copy, w, s)
        n[s] += 1
    assert i == len(F), (copy, i, len(F))
    return n


if __name__ == '__main__':
    for copy in (626, 627):
        n = count(copy)
        t = sum(n.values())
        g = t - n['no']
        print(f"c. {copy}: {g} of {t} words given by the key ({100 * g / t:.1f}%); {n['exact']} ({100 * n['exact'] / t:.1f}%) without a doubtful figure")
    a, b = ([w['status'] != 'no' for w in words(c)] for c in (626, 627))
    print(f'in one copy or the other: {sum(x or y for x, y in zip(a, b))} of {len(a)}')
    first = sum(all(u in KEY for u in signs(w)) and ''.join(KEY[u][0] for u in signs(w)) == w['reading'].replace('_', '') for w in words(626))
    print(f'c. 626 with the first value of every sign only, as divided in words_626.tsv: {first}')
    use = {}
    for c in (626, 627):
        for w in words(c):
            if w['status'] != 'no':
                for u in signs(w):
                    use.setdefault(u, set()).add(w['no'])
    one = {u for u in KEY if len(use.get(u, ())) < 2}
    print('signs found in one place of the text only:', ', '.join(sorted(one)))
    print('c. 626 without the words that need one of them:', sum(w['status'] != 'no' and not one & set(signs(w)) for w in words(626)))
