"""Check the proposed expansion of opion using the frozen keys alone and a lexicon."""
from collections import Counter, defaultdict
from itertools import combinations
import gzip
import json
import re

from code_context import BASE, literal, streams


def windows(text, n):
    yield from ((m.start(), m[1]) for m in re.finditer(r'(?=([a-z]{%d}))' % n, text))


def swaps(pages):
    # This comparison uses only the raw labels after divider removal.
    groups = defaultdict(list)
    for (hand, _), data in pages.items():
        if hand == 1:
            for i in range(len(data)-6):
                signs = tuple(sign for _, sign in data[i:i+7])
                if len(set(signs)) == 7:
                    groups[frozenset(signs)].append((data[i][0], signs))
    counts = Counter()
    for entries in groups.values():
        for (a, x), (b, y) in combinations(entries, 2):
            order = [x.index(sign) for sign in y]
            if all(order[j] == i for i, j in enumerate(order)):
                pairs = sum(i != j for i, j in enumerate(order)) // 2
                counts[pairs] += 1
                if pairs == 3:
                    print('three swaps', a, b, x, y)
    print('pairs by swaps', sorted(counts.items()))


def main():
    pages = defaultdict(list)
    for hand, loc, sign in streams():
        pages[hand, loc[0]].append((loc, sign))
    swaps(pages)
    texts = {k: literal([s for _, s in data], k[0]) for k, data in pages.items()}
    anchor = (0, 'f160v-end')
    word = ''.join(letter for ((_, line, pos), _), letter in zip(pages[anchor], texts[anchor])
                   if line == '21' and 2 <= pos <= 6)
    assert word == 'opion'
    with gzip.open(BASE.parents[1] / 'lang/lexicons/fr.json.gz', 'rt') as source:
        words = json.load(source)
    match = re.compile('.*' + '.*'.join(word) + '.*')
    print('lexicon', len(words), [w for w in words if 5 <= len(w) <= 7 and match.fullmatch(w)])
    hits = Counter()
    for k, text in texts.items():
        if k[0] != 1:
            continue
        for n in range(5, 8):
            for i, form in windows(text, n):
                if n == 7:
                    hits[form] += 1
                if match.fullmatch(form):
                    print(pages[k][i][0], form, [s for _, s in pages[k][i:i+n]])

    # Ask how often a similar expansion gives a misleading match elsewhere.
    vocabulary = {w.replace('v', 'u').replace('j', 'i').replace('y', 'i') for w in words}
    reduced = defaultdict(set)
    for form, count in hits.items():
        if count >= 2 and form in vocabulary:
            for i in range(1, 5):
                reduced[form[:i] + form[i+2:]].add(form)
    for k, text in texts.items():
        if k[0] == 0:
            for i, fragment in windows(text, 5):
                if fragment not in vocabulary:
                    for form in sorted(reduced.get(fragment, ())):
                        if form not in text[max(0, i-2):i+7]:
                            print(pages[k][i][0], fragment, form, text[max(0, i-4):i+10])


if __name__ == '__main__':
    main()
