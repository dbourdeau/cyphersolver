"""The five letters of 1674 counted twice: by the key alone, and with the words of the time (clear_words.tsv).
Run from the repository root: python3 targets/beuningen1676/letters1674/recount.py

clear_words.tsv lists every group that the key alone does not give whole (the maintainers' count of 26 Dec 2026, with the
changes of 29 Dec 2026). Each row is compared here with period_readings.tsv and with the output of the key (check.py)."""
import json
from collections import Counter

import check

DOC = {'june1674': '1674-06-19', 'sept1674': '1674-09-11', 'nov17_1674': '1674-11-27a', 'nov27_1674': '1674-11-27b',
       'dec1674': '1674-12-14'}


def main():
    k = check.key()
    period = {(r['letter'], r['page'], r['n']): r for r in check.rows('period_readings.tsv')}
    groups = Counter(p[0] for p in period)
    holes, given = Counter(), Counter()
    for r in check.rows('clear_words.tsv'):
        p = period[r['letter'], r['page'], r['n']]
        assert (p['group'], p['period_word']) == (r['group'], r['word of the time']) and p['period_word'], r
        assert check.decode(r['group'], k) == r['key output'], (r, check.decode(r['group'], k))
        assert r['counts'] in ('yes', 'no'), r
        holes[r['letter']] += 1
        given[r['letter']] += r['counts'] == 'yes'
    texts = {t['doc']: t for t in json.loads((check.H.parent / 'profile.json').read_text(encoding='utf-8'))['outcome']['texts']}
    for L in check.LETTERS:
        n, left = groups[L], holes[L] - given[L]
        print(f'{L:12} by the key alone {n - holes[L]}/{n} = {1 - holes[L] / n:.4f}; with the words of the time {n - left}/{n} = {1 - left / n:.4f}')
        t = texts[DOC[L]]
        assert (t['cipher_words'], t['holes'], t['read_share']) == (n, left, round(1 - left / n, 4)), L
    n, h, g = sum(groups.values()), sum(holes.values()), sum(given.values())
    print(f'{"all":12} by the key alone {n - h}/{n}; with the words of the time {n - h + g}/{n}')


if __name__ == '__main__':
    main()
