#!/usr/bin/env python3
"""Counts for gronsveld1753. python3 count.py [--check]

A cipher word is one spelled word or one number of the word lists. For each letter:
  others    words that the values of the OTHER letters (and the key of gronsvelt1754) give, all signs of the word; this is the count
  before    the same with only what was known before that letter was opened: gronsvelt1754 for 3 April, and the key sealed on
            2 January 2027 (gronsvelt1754 + 3 April) for the other letters
  fit       all values, those from the letter's own clear copy included; no test
"""
import csv
import pathlib
import random
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as D
sys.path.remove(str(HERE))
# words for the open groups, in order: as many as the clear copy has there, or one where it has none
OPEN = {'1753apr3': [1, 1, 3], '1753jan20': [1, 1, 1, 1, 1], '1753aug14': [1, 1], '1754may18': [1, 1, 1, 1], '1756feb14': [1, 2]}


def rows():
    with open(HERE / 'key.tsv', encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def key1754():
    text = (HERE.parent / 'gronsvelt1754' / 'key.tsv').read_text(encoding='utf-8').splitlines()
    return {r['group']: r['value'] for r in csv.DictReader([x for x in text if x[0] != '#'], delimiter='\t') if r['group'].isdigit()}


def main():
    R, key, res = rows(), D.load_key(), []
    places = {(r['table'], r['code']): {p.split()[0] for p in r['places'].split('; ')} for r in R}
    known = {(r['table'], r['code']) for r in R if r['source'] == 'gronsvelt1754'}
    tot = [0] * 4
    print('letter      signs  words  others        before        fit')
    for L in D.LETTERS:
        W = D.words(L)
        cipher = [w for k, _, w in W if k == 'word']
        opened = [w for k, _, w in W if k == 'open']
        assert len(opened) == len(OPEN[L]), (L, len(opened))
        total = len(cipher) + sum(OPEN[L])
        others = lambda t, c: (t, c) in known or places[t, c] - {L}
        before = lambda t, c: (t, c) in known or (L != '1753apr3' and '1753apr3' in places[t, c])
        o = sum(all(others(t, c) for _, t, c in w) for w in cipher)
        b = sum(all(before(t, c) for _, t, c in w) for w in cipher)
        signs = sum(map(len, cipher)) + sum(map(len, opened))
        print(f'{L}  {signs:5}  {total:5}  {o:3} ({o / total:.1%})  {b:3} ({b / total:.1%})  {len(cipher):3} ({len(cipher) / total:.1%})')
        res += [signs, total, o, b, len(cipher)]
        tot = [x + y for x, y in zip(tot, (total, o, b, len(cipher)))]
        if '-v' in sys.argv:
            print('   others:', ' '.join(''.join(key[t, c] for _, t, c in w) if all(others(t, c) for _, t, c in w) else '..' for w in cipher))
    print(f'all letters        {tot[0]:5}  {tot[1]:3} ({tot[1] / tot[0]:.1%})  {tot[2]:3} ({tot[2] / tot[0]:.1%})  {tot[3]:3} ({tot[3] / tot[0]:.1%})')
    res += tot

    # the last third of 3 April with the key of gronsvelt1754 unchanged
    k54 = key1754()
    y = [(c, key[t, c]) for k, _, w in D.words('1753apr3') if k == 'word' for _, t, c in w if t == "821'''" and c in k54]
    rng, vals, null = random.Random(1753), list(k54.values()), []
    for _ in range(2000):
        rng.shuffle(vals)
        f = dict(zip(k54, vals))
        null.append(sum(f[c] == v for c, v in y))
    agree = sum(k54[c] == v for c, v in y)
    print(f'3 April, key of gronsvelt1754 unchanged: {agree} of {len(y)} placed letter signs agree; 2000 shuffled keys: mean {sum(null) / 2000:.1f}, most {max(null)}')
    two = [q for q, p in places.items() if len(p | ({'1754'} if q in known else set())) > 1]
    per = {t: (sum(q[0] == t for q in places), sum(q[0] == t for q in two)) for t in dict.fromkeys(q[0] for q in places)}
    print('values, and how many of them stand in two letters or more (gronsvelt1754 counted as a letter):', per)
    res += [agree, len(y), len(places), len(two)]

    # the word lists are alphabetical
    al = {}
    for r in R:
        if r['table'] == 'word list' and r['source'] != 'gronsvelt1754' and {p.split()[0] for p in r['places'].split('; ')} - {'1753apr3'}:
            m = re.fullmatch(r"(\d+)(.*?)_?", r['code'])
            v = r['value'].lower().replace('y', 'ij').replace(' ', '').replace(':', '')
            if v:
                # the list with the caron runs from w to z, and its s is the z of that list (saak = zaak)
                al.setdefault(m[2], []).append((int(m[1]), 'z' + v[1:] if m[2] == 'v' and v[0] == 's' else v))
    ok = n = 0
    for v in al.values():
        v.sort()
        for i in range(len(v)):
            for j in range(i + 1, len(v)):
                if v[i][1][:2] != v[j][1][:2]:
                    n += 1
                    ok += v[i][1] < v[j][1]
    print(f'new words of the lists in alphabetical order, pairs with the same mark and another beginning: {ok} of {n}')
    res += [ok, n]
    for L in D.LETTERS:
        check_reading(L, key)
    if '--check' in sys.argv:
        assert res == EXPECT, res
        print('OK count')
    else:
        print(res)


def norm(x):
    return re.sub(r'[^a-zà-ÿ]', '', x.lower())


def check_reading(L, key):
    """the double brackets of the reading hold exactly what the signs give; words in single brackets come from the clear copy"""
    text = ' '.join(re.findall(r'⟦(.*?)⟧', (HERE / L / 'reading.md').read_text(encoding='utf-8'), flags=re.S))
    have = ''.join(norm(x) for x in re.sub(r'\[[^\]]*\]', ' ', text).split())
    want = ''.join(norm(key[t, c]) for k, _, w in D.words(L) if k == 'word' for _, t, c in w)
    i = next((i for i, (a, b) in enumerate(zip(have, want)) if a != b), min(len(have), len(want)))
    assert have == want, (L, have[max(0, i - 20):i + 20], want[max(0, i - 20):i + 20])


EXPECT = [201, 110, 31, 19, 105, 232, 76, 12, 5, 71, 67, 44, 18, 11, 42, 119, 77, 25, 17, 73, 29, 12, 0, 0, 9, 319, 86, 52, 300,
          38, 38, 474, 127, 961, 999]
if __name__ == '__main__':
    main()
