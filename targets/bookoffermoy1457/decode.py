"""Apply key.tsv to cipher.txt sign by sign. `python decode.py` writes decryption.txt; `--control` writes control.txt."""
import csv, itertools, os, sys
D = os.path.dirname(os.path.abspath(__file__))
ROWS = {r['sign']: r['value'] for r in csv.DictReader(open(os.path.join(D, 'key.tsv'), encoding='utf-8'), delimiter='\t')}
ABBR = {k: v for k, v in ROWS.items() if k.startswith('(')}   # scribal abbreviations
KEY = {k: v for k, v in ROWS.items() if k not in ABBR}        # the seven vowel signs


def lines():
    for l in open(os.path.join(D, 'cipher.txt'), encoding='utf-8'):
        if l.startswith('L'):
            lab, t = l.rstrip('\n').split('\t')
            yield lab, [w.split() for w in t.split(' / ')]


def value(sign, key=KEY):
    if sign == '[..]':
        return None
    if sign in ABBR:
        return ABBR[sign]
    s = sign.strip('()')
    return key.get(s, s)


def word(w, key=KEY):
    return ''.join(value(s, key) or '[..]' for s in w)


def ed(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1):
            q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]


# visible words against the corresponding words of the printed witnesses (the nearer one is taken):
# Liber Hymnorum T (LH), Book of Lismore (Lis), O'Donnell (OD). Words with no counterpart are left out.
REF = {('L1', 0): ['cris'], ('L1', 1): ['mobi'], ('L1', 2): ['nipdar'], ('L2', 1): ['lo'], ('L2', 2): ['niro', 'nir'],
       ('L2', 3): ['oslaicced', 'hosluigedh'], ('L3', 0): ['niro', 'nir'], ('L3', 1): ['dunad'], ('L3', 2): ['im'],
       ('L4', 0): ['colum'], ('L4', 1): ['cille']}


def control():
    W = {(l, i): [s for s in w if s != '[..]'] for l, ws in lines() for i, w in enumerate(ws)}
    signs, out = list(KEY), []
    cost = {}
    for k, refs in REF.items():
        used = [s for s in signs if s in [x.strip('()') for x in W[k]]]
        t = {}
        for vs in itertools.product('aeiou', repeat=len(used)):
            d = word(W[k], dict(zip(used, vs))).lower()
            t[vs] = min(ed(d, r) for r in refs)
        cost[k] = ([signs.index(s) for s in used], t)
    for vs in itertools.product('aeiou', repeat=len(signs)):
        out.append((sum(t[tuple(vs[i] for i in idx)] for idx, t in cost.values()), vs))
    mine = tuple(KEY[s] for s in signs)
    m = next(c for c, v in out if v == mine)
    cs = sorted(c for c, _ in out)
    r = [f'signs {" ".join(signs)}; every assignment of a, e, i, o, u to the seven signs: {len(out)}',
         f'letters differing from the printed words, this key: {m}',
         f'assignments better than this key: {sum(c < m for c in cs)}; equal: {sum(c == m for c in cs) - 1}',
         f'median assignment: {cs[len(cs)//2]}; best other: {min(c for c, v in out if v != mine)}',
         'best five: ' + '; '.join(f'{"".join(v)}={c}' for c, v in sorted(out)[:5])]
    return '\n'.join(r) + '\n'


if __name__ == '__main__':
    if '--control' in sys.argv:
        t, f = control(), 'control.txt'
    else:
        t, f = ''.join(f'{l}  {" ".join(word(w) for w in ws)}\n' for l, ws in lines()), 'decryption.txt'
    open(os.path.join(D, f), 'w', encoding='utf-8', newline='\n').write(t)
    print(t)
