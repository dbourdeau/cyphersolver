"""Test the shared freight and capacity sign with and without editorial word boundaries."""
import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from capacity_check import pattern_at, sign_evidence
from replay import rows

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lang import lm


def windows(pattern):
    return [pattern[i:i + 5] for i in range(len(pattern) - 4)
            if '_' in pattern[i:i + 5] and '?' not in pattern[i:i + 5]]


def report(model, contexts):
    for context in contexts:
        terms = windows(context)
        if not terms:
            print(f'{context!r}: no usable five-letter window')
            continue
        scores = {c: sum(model.score(w.replace('_', c)) for w in terms)
                  for c in lm.alphabet('early', False)}
        order = sorted(scores, key=scores.get, reverse=True)
        print(f'{context!r}: {terms}, best {order[0]}, t rank {order.index("t") + 1}/{len(order)}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('corpus', type=Path, help='corrected regional training text')
    args = parser.parse_args()
    signs = [label for r in rows('decipherment.tsv') for label in r['reviewed_groups'].split()]
    omitted = ((142, 158), (179, 204))
    training = [w for w in rows('word_alignment.tsv') if all(
        int(w['last']) < a or int(w['first']) > b for a, b in omitted)]
    evidence = sign_evidence(signs, training)
    shared = signs[149 - 1]
    assert [n for n, sign in enumerate(signs, 1) if sign == shared] == [149, 193]

    def mask(start, end):
        pattern, _ = pattern_at(signs, evidence, start, end)
        labels = signs[start - 1:end]
        return ''.join('_' if sign == shared else c for sign, c in zip(labels, pattern, strict=True))

    freight = mask(145, 150)
    number = mask(186, 192)
    unit = mask(193, 201)
    print('Held-out freight, number and unit:', freight, number, unit)
    # Include the next word to check for usable right-hand context at the freight site.
    print('Project model without spaces:')
    contexts = [mask(142, 158), number + unit, unit]
    report(lm.load('es-golden-age-nospace', order=5), contexts)
    spaced = lm.norm(args.corpus.read_text(encoding='utf-8'), 'early', True)
    plain = spaced.replace(' ', '')
    offsets = [i for i, c in enumerate(spaced) if c != ' ']
    for stem in ('conel', 'tonel'):
        spans = Counter(spaced[offsets[m.start()]:offsets[m.end()-1] + 1]
                        for m in re.finditer(stem, plain))
        print(stem, dict(spans))
    tokens = spaced.split()
    print('Words containing tonel:', dict(Counter(w for w in tokens if 'tonel' in w)))
    for pattern in (freight, unit):
        expr = pattern.replace('?', '[a-z]').replace('_', '[a-z]')
        matches = Counter(word for word in tokens if re.fullmatch(expr, word))
        print('Full token', pattern, dict(matches))
    print('Regional model without spaces:')
    report(lm.DenseLM.build(plain, 5, lm.alphabet('early', False)), contexts)
    variants = [
        ('all tokens', spaced),
        ('omit exact toneladas tokens', ' '.join(w for w in tokens if w != 'toneladas')),
        ('omit tokens containing tonel', ' '.join(w for w in tokens if 'tonel' not in w)),
    ]
    for label, corpus in variants:
        print(f'Regional model with spaces, {label}:')
        model = lm.DenseLM.build(corpus, 5, lm.alphabet('early', True))
        report(model, [f' {freight} {mask(151, 155)}', f' {unit}', f'{number} {unit}'])


if __name__ == '__main__':
    main()
