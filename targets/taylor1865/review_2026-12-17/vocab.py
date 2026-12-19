"""Exploratory 11 April test, all 40 omissions. Supply the seven OCR texts in sources.md."""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import re
import sys

from corpus import VOLUMES
from lee import apply

# Kovacs's union, supplemented with his omitted second slot of group 6.
SLOTS = [
    ['B', 'NJIH', 'HAN'], ['MTF', 'CGKR'], ['G', 'AR', 'VN', 'E', 'FC', 'DCGFTL', 'EC'],
    ['DCGL', 'Y'], ['HAXL', 'F', 'VU', 'X', 'CAO', 'F', 'IJ'],
    ['NFH', 'VN', 'X', 'Z', 'COI', 'IJD', 'NH'], ['Y', 'NH', 'HAFO'],
    ['YZJ', 'IFJ'], ['UV', 'A', 'S', 'U', 'Q', 'IJF', 'E']]
TYPES = ((3, 'SW', 1), (14, 'BWH', 1), (34, 'WVXZOIN', 0), (41, 'YWF', 1),
         (18, 'GRVEFIE', 5), (25, 'IY', 0), (44, 'ZT', 1), (46, 'UASUQTE', 5))
ABC = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def vocabulary(folder, with_triples=False, omit=None):
    triples = set()
    counts = Counter()
    pairs = Counter()
    checks = ('READYTOMOVEFROMNEW', 'SITUATIONANDCHANCES', 'THESEQUESTIONSBEFORE',
              'REMOVALEASTWARD', 'CONFIRMSREPORTOFENEMY', 'YOURMAINFORCEWILL',
              'FREIGHTFORMR', 'CARLOADOFPRIVATE', 'SEENMRFRESENIUS', 'ACARLOADOF')
    print('Letter-only OCR checks', checks)
    for code, digest in dict(VOLUMES, **{
        '014602': '5274cef7696753cd1a253fb361b7c1031dc8185b3b7cb4ec49cafb9e98a3b524',
        '014502': 'deedc81b82c886f8ab5d6dcfdbce73dbaaf5fe18deb21c9c433123f712010f59'}).items():
        if code == omit:
            continue
        path = folder / f'warofrebellion{code}rootrich_djvu.txt'
        if not path.exists():
            path = folder / f'or{code}.txt'
        data = path.read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(code)
        text = re.sub(r'-\s+(?=[a-z])', '', data.decode('utf-8')).upper()
        compact = re.sub('[^A-Z]', '', text)
        print(code, [compact.count(s) for s in checks])
        words = [w.replace('-', '') for w in re.findall('[A-Z]+(?:-[A-Z]+)*', text)]
        counts.update(words)
        pairs.update(zip(words, words[1:]))
        if with_triples:
            lengths = [7] + list(map(len, SLOTS)) + [3]
            shapes = set()
            for j in range(1,10):
                lens = lengths[:]
                lens[j] -= 1
                shapes.update(zip(lens, lens[1:], lens[2:]))
            triples.update((a,b,c) for a,b,c in zip(words,words[1:],words[2:])
                           if (len(a),len(b),len(c)) in shapes)
    if with_triples:
        return counts, pairs, triples
    print('Types', len(counts))
    return counts, pairs


def omit_site(counts, threshold):
    bylen = defaultdict(list)
    for word, n in counts.items():
        if n >= threshold and (len(word) > 1 or word in ('A', 'I')):
            bylen[len(word)].append(word)

    @lru_cache(None)
    def score(choices, start):
        allowed = [set(apply(c, phase=start+i) for c in opts) for i, opts in enumerate(choices)]
        scores = [(sum(c not in opt for c, opt in zip(word, allowed)), word) for word in bylen[len(choices)]]
        d = min(s[0] for s in scores)
        return d, sorted((w for s, w in scores if s == d), key=lambda w: (-counts[w], w))

    print('Minimum occurrences', threshold)
    rows = []
    for a, group in enumerate(SLOTS):
        for b in range(len(group)):
            i = 14
            cost = 0
            candidate = []
            for g, slots in enumerate(SLOTS):
                row = tuple(s for j, s in enumerate(slots) if (a,b) != (g,j))
                d, words = score(row, i)
                i += len(row)
                cost += d
                candidate.append((d, words))
            assert i == 53
            rows.append((cost, a+5, b+1, candidate))
    assert len(rows) == 40
    print('Cost, site and most frequent minimum-cost word per group')
    for cost, a, b, options in sorted(rows):
        print(cost, f'{a}.{b}', ' '.join(w[0] for d,w in options))
    for cost, a, b, options in sorted(rows):
        if (a,b) == (6,2) or cost == min(r[0] for r in rows):
            print('All ties for site', a, b)
            for g, (d, words) in enumerate(options, 5):
                print(g, d, len(words), [(w, counts[w]) for w in words])


def joint(counts, pairs, threshold, tied):
    # No English strings supplied. Each family is one unknown repeated letter.
    # Indices are 1-based in the 40-slot model. Excludes groups 1-4 and 14-21.
    family = {(5,2): 0, (10,1): 0, (11,2): 0, (7,6): 1, (8,1): 1,
              (12,2): 2, (13,6): 2}
    if not tied:
        family = {site: j for j,site in enumerate(sorted(family))}
    bylen = defaultdict(list)
    for word, n in counts.items():
        if n >= threshold and (len(word) > 1 or word in ('A', 'I')):
            bylen[len(word)].append(word)

    @lru_cache(None)
    def alternatives(g, start, skip):
        row = [(family.get((g,i)), chars) for i, chars in enumerate(SLOTS[g-5],1) if i != skip]
        table = []
        for word in bylen[len(row)]:
            ct = apply(word, phase=start, direction=1)
            if all(f is not None or c in opts for c,(f,opts) in zip(ct,row)):
                table.append((word, {f:c for c,(f,_) in zip(ct,row) if f is not None}))
        return sorted(table)

    print('Joint test, minimum occurrences', threshold, 'tie repeated letters', tied)
    ranked = Counter()
    winners = []
    best = -1
    total = 0
    for group, row in enumerate(SLOTS,5):
        for site in range(1,len(row)+1):
            if not tied:
                # Count extensions of each last word and score without enumerating whole phrases.
                states = {('BROUGHT', 0): (1, [()])}
                start = 14
                for g, slots in enumerate(SLOTS,5):
                    next_states = {}
                    options = alternatives(g, start, site if g == group else 0)
                    start += len(slots) - (g == group)
                    for (prev, score), (n, samples) in states.items():
                        for word, _ in options:
                            key = (word, score + (pairs[prev,word] > 0))
                            m, ex = next_states.get(key, (0, []))
                            next_states[key] = (m+n, ex+[s+(word,) for s in samples[:10-len(ex)]])
                    states = next_states
                for (prev, score), (n, samples) in states.items():
                    value = score + (pairs[prev,'AND'] > 0)
                    total += n
                    ranked[value] += n
                    if value > best:
                        winners = []
                        best = value
                    if value == best:
                        for words in samples[:10-len(winners)]:
                            nums = [pairs[p,q] for p,q in zip(('BROUGHT',)+words,words+('AND',))]
                            winners.append((group,site,' '.join(words),nums))
                continue
            solutions = [([], {})]
            start = 14
            for g, slots in enumerate(SLOTS,5):
                options = alternatives(g, start, site if g == group else 0)
                start += len(slots) - (g == group)
                solutions = [(words+[word], {**chosen, **new})
                             for words,chosen in solutions for word,new in options
                             if all(chosen.get(f,c) == c for f,c in new.items())]
            assert start == 53
            if solutions and tied:
                print('Site', group, site, 'solutions', len(solutions))
                print('Letters', sorted(set(''.join(chosen[i] for i in range(3)) for _,chosen in solutions)))
                for g, forms in enumerate(zip(*(words for words,_ in solutions)), 5):
                    print(g, sorted(set(forms)))
            total += len(solutions)
            for words, chosen in solutions:
                seq = ['BROUGHT'] + words + ['AND']
                nums = [pairs[p,q] for p,q in zip(seq,seq[1:])]
                value = sum(n > 0 for n in nums)
                ranked[value] += 1
                if value > best:
                    winners = []
                    best = value
                if value == best:
                    winners.append((group, site, ' '.join(words), nums))
    print('Scores', sorted(ranked.items()), 'winners', ranked[best])
    for winner in winners[:10]:
        print('Best', *winner)
    print('Total', total)


def families(counts):
    print('Repeated sign families, all other proposed choices fixed')
    for lo, hi in [(0,4),(4,6),(6,8)]:
        for letter in ABC:
            words = [apply(c[:i] + letter + c[i+1:], phase=offset) for offset,c,i in TYPES[lo:hi]]
            print(lo, letter, ' '.join(words), [counts[w] for w in words])


if __name__ == '__main__':
    counts, pairs = vocabulary(Path(sys.argv[1]))
    for limit in (1, 3):
        omit_site(counts, limit)
        for tied in (True, False):
            joint(counts, pairs, limit, tied)
    families(counts)
