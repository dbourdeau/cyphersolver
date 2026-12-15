"""Repeat the internal 26 May comparison against the original, uncorrected gloss."""
from random import Random
from replay import key, read, table


def score(values, units, gloss, spans):
    result = ''.join(values.get(u, '·') for u in units).replace('й', 'и')
    target = gloss.replace('й', 'и')
    letters = sum(g != '?' and g == p for g, p in zip(target, result, strict=True))
    words = sum(result[i:j] == target[i:j] for i, j in spans)
    return letters, words


def check():
    rows = table('p49.tsv')
    units = [u for row in rows for u in row['units'].split()]
    gloss = ''.join(row['original_gloss'] for row in rows)
    spans = []
    end = 0
    for word in read('p49_words.txt').split():
        start = gloss.index(word, end)
        end = start + len(word)
        spans.append((start, end))
    values = {u: v for u, v in key().items() if u not in ('so', 'te')}
    # Restore the earlier inventory in sorted order for the historical shuffle.
    values = dict(sorted({**values, 'ta': 'щ'}.items()))
    n = len(gloss) - gloss.count('?')
    letters, words = score(values, units, gloss, spans)
    assert (letters, n, words, len(spans)) == (202, 221, 23, 33)
    print(f'B49 without so: {letters}/{n} letters ({letters/n:.1%}), {words}/{len(spans)} words')
    for seed in (666, 2026):
        rng = Random(seed)
        reached = 0
        for _ in range(2000):
            column = list(values.values())
            rng.shuffle(column)
            trial = dict(zip(values, column, strict=True))
            reached += score(trial, units, gloss, spans)[1] >= words
        print(f'Seed {seed}: {reached}/2000 shuffles reached the word count')
        assert reached == 0


if __name__ == '__main__':
    check()
