"""Test of the key: leave out one word, build the key from the signs and glosses of all the others, and read the word with it.

A word passes when every sign has a value from other words and the result is the gloss (u = v, i = j). The clerk wrote "knecht" and "warten"
where the signs give knechte and warte: those are listed apart. Signs as in copy 1. The last sign of "schenck" (KT or KQ, doubts.tsv) is run both ways.

  python targets/kassel1534/holdout.py
"""
import collections
import decode as d

WORDSIGNS = {'O-', 'PI', 'Z=', '4'}
n = lambda s: s.lower().replace('v', 'u').replace('j', 'i')


def run(last):
    P = []
    for r in d.table('copies.tsv'):
        s, g = r['copy 1'].split(), n(r['period gloss'])
        if g == 'schenck':
            s[-1] = last
        P.append((s, g, [(s[0], '[%s]' % g)] if s[0] in WORDSIGNS else list(zip(s, g)) if g not in ('geschutz',) else []))
    res = collections.defaultdict(list)
    for i, (s, g, _) in enumerate(P):
        v = collections.defaultdict(collections.Counter)
        for j, p in enumerate(P):
            if j != i:
                for a, b in p[2]:
                    v[a][b] += 1
        t = ''.join(v[x].most_common(1)[0][0] if v[x] else '?' for x in s).strip('[]')
        res['exact' if t == g else 'ending' if '?' not in t and (t + 'n' == g or t == g + 'e') else 'fail'].append((t, g))
    print('last sign of schenck %s: %d words, %d as the gloss, %d but for the ending of the gloss, %d not: %s'
          % (last, len(P), len(res['exact']), len(res['ending']), len(res['fail']), ', '.join('%s for %s' % x for x in res['fail'])))


if __name__ == '__main__':
    run('KT')
    run('KQ')
