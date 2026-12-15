"""Same-sign repetitions among nearby equal letters, within physical lines."""
from collections import Counter
import csv
from fractions import Fraction

from code_context import BASE, literal


def lines(hand):
    for path in sorted(BASE.glob('f*/lines.tsv')):
        if int(path.parent.name.startswith('f2')) != hand:
            continue
        with path.open(encoding='utf8') as f:
            for row in csv.DictReader(f, delimiter='\t'):
                yield path.parent.name, row['line'], row['signs'].split()


def compare(hand, keep):
    groups = Counter()
    same = Counter()
    expected = Counter()
    for page, line, signs in lines(hand):
        letters = literal(signs, hand)
        for letter in sorted(set(letters) - {'?'}):
            if keep and letter not in keep:
                continue
            places = [i for i, a in enumerate(letters) if a == letter]
            n = len(places)
            if n < 2:
                continue
            counts = Counter(signs[i] for i in places)
            probability = Fraction(sum(c*(c-1) for c in counts.values()), n*(n-1))
            for i, j in zip(places, places[1:]):
                gap = min(j-i, 4)
                groups[gap] += 1
                expected[gap] += probability
                if signs[i] == signs[j]:
                    same[gap] += 1
                    if gap == 1 and not keep:
                        print(page, line, i+1, signs[i])
    for gap in range(1, 5):
        print(hand+1, keep or 'all', gap, same[gap], groups[gap], round(float(expected[gap]), 2))


if __name__ == '__main__':
    for hand in (0, 1):
        compare(hand, '')
        compare(hand, 'e')
