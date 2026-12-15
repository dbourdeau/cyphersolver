"""Post hoc French dictionary test, with no sign values supplied.

Keep the proposed word divisions and treat 3 and 4 as one unknown letter.
Skip the initials. Any word of four or more signs may lack e, s, es or ez.
"""
import hashlib
import json
import random
import re
import sys
import unicodedata
from collections import defaultdict
from functools import cache
from pathlib import Path

from replay import read


def shape(seq):
    return tuple(seq.index(x) for x in seq)


def words():
    tokens = iter(map(int, re.findall(r'[0-9]+', read('transcription.txt'))))
    rows = [tuple(next(tokens) for _ in range(n))
            for n in (4, 2, 4, 5, 6, 6, 3, 7, 4, 4, 4, 3, 5)]
    assert next(tokens, None) is None
    del rows[6]  # Initials, not a dictionary word.
    return [tuple(3 if x == 4 else x for x in row) for row in rows]


def candidates(path, rows):
    source = Path(path).read_bytes()
    assert hashlib.sha256(source).hexdigest() == '75e81515ed0714c8d98d6aa0cc71ba3094834653de005f9bdbb874257639e92d'
    vocab = set()
    for word in json.loads(source):
        if ' ' not in word and '-' not in word:
            plain = unicodedata.normalize('NFD', word.lower())
            vocab.add(re.sub('[^a-z]+', '', plain))
    vocab.discard('')
    print(len(vocab), 'normalized words, 0 fixed signs')
    pools = {shape(row): set() for row in rows}
    for word in vocab:
        for suffix in ('', 'e', 's', 'es', 'ez'):
            n = len(word) - len(suffix)
            if 2 <= n <= 7 and (not suffix or (n >= 4 and word.endswith(suffix))):
                stem = word[:n]
                pattern = shape(stem)
                if pattern in pools:
                    pools[pattern].add(stem)
    return [sorted(pools[shape(row)]) for row in rows]


def solver(pools):
    # Start with the tightest repeat pattern, then reuse known positions.
    order = (6, 10, 4, 5, 2, 7, 8, 9, 0, 11, 3, 1)

    @cache
    def index(j, known):
        lookup = defaultdict(list)
        for word in pools[j]:
            lookup[tuple(word[p] for p in known)].append(word)
        return lookup

    def search(rows, key, depth=0):
        if depth == len(order):
            yield ' '.join(''.join(key[x] for x in row) for row in rows)
            return
        j = order[depth]
        row = rows[j]
        known = tuple(p for p, x in enumerate(row) if x in key)
        letters = tuple(key[row[p]] for p in known)
        for word in index(j, known).get(letters, ()):
            new = key | dict(zip(row, word))
            if len(set(new.values())) == len(new):
                yield from search(rows, new, depth + 1)

    return search


def shuffle(row, rng):
    # Move singletons within each word, preserving its repeated positions.
    single = [x for x in row if row.count(x) == 1]
    perm = dict(zip(single, rng.sample(single, len(single))))
    return tuple(perm.get(x, x) for x in row)


if __name__ == '__main__':
    rows = words()
    solve = solver(candidates(sys.argv[1], rows))
    fits = sorted(solve(rows, {}))
    print(len(fits), 'dictionary completions, initials omitted')
    for fit in fits:
        print('fit', fit)
    rng = random.Random(18991125)
    trials = 10000
    matches = 0
    for _ in range(trials):
        sample = [shuffle(row, rng) for row in rows]
        matches += next(solve(sample, {}), None) is not None
    print('internal shuffles admitting any complete dictionary fit', matches, '/', trials)
