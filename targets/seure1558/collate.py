"""Audit Robinson's outputs and compare clipped rows without changing the key."""
from collections import Counter
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent
source = (ROOT / 'KEY_AND_DECRYPTION.txt').read_text(encoding='utf8')
key = dict(line.split(' = ') for line in source.split('\nKEY\n')[1].split('tri =')[0].splitlines() if ' = ' in line)
pairs = {}
for chunk in source.split('\nDECRYPTION\n')[1].split('\n\n'):
    lines = chunk.strip().splitlines()
    if len(lines) == 3 and '|' in lines[1]:
        pairs[lines[0]] = (lines[1].split('|'), lines[2].split('|'))

# Check every transcription and replay the published alternatives. Never use
# bracketed readings as anchors. A bar prevents crossing an uncertain position.
streams, labels = {}, {}
total = signifying = assigned = 0
for doc in ('39', '40', '41', '43', '44'):
    def rows(kind):
        return dict(line.split('\t') for line in
                    (ROOT / f'texts/no{doc}_{kind}.txt').read_text(encoding='utf8').splitlines()
                    if '\t' in line)

    outputs = rows('decryption')
    chars, origins = [], []
    for row, transcription in rows('transcription').items():
        signs, values = pairs[row]
        assert signs == transcription.split('|')
        assert ''.join(values).replace('∅', '') == outputs[row]
        for j, (sign, out) in enumerate(zip(signs, values, strict=True)):
            total += 1
            if out in ('∅', '⌫'):
                if out == '⌫':
                    assert sign == 'tri'
                elif key.get(sign) != '∅' and not sign.startswith('?'):
                    assert signs[j+1:j+2] == ['tri'] or (row, j+1) == ('39--4', 19)
                continue
            signifying += 1
            if out.startswith('['):
                part = '?' if out == '[...]' else '|'
            else:
                assert out in key[sign].split('/')
                assigned += 1
                part = out
            chars.append(part)
            origins.extend([(row, j+1)] * len(part))
    streams[doc], labels[doc] = ''.join(chars), origins

assert len(pairs) == 397 and (total, signifying, assigned) == (9405, 8857, 8819)
print(f'{assigned}/{signifying} assigned, {total} total positions')


def minimum(word):
    # Fewest emitting signs for this exact string under the published key.
    values = {v for entry in key.values() for v in entry.split('/')}
    cost = [0]
    for end in range(1, len(word) + 1):
        cost.append(min(cost[i] + 1 for i in range(end) if word[i:end] in values))
    return cost[-1]


def ref(doc, i):
    row, j = labels[doc][i]
    return f'{row}.{j}'


# Require a unique exact match of both flanks in each of the other two
# copies, with an identical intervening string. Never use the target's gap.
@cache
def indexed(doc, k):
    index = {}
    for i in range(len(streams[doc]) - k + 1):
        index.setdefault(streams[doc][i:i+k], []).append(i)
    return index


def bridge(doc, left, right):
    text = streams[doc]
    hits = []
    for i in indexed(doc, len(left)).get(left, ()):
        start = i + len(left)
        for end in range(start + 1, start + 7):
            if text.startswith(right, end) and text[start:end].isalpha():
                hits.append((text[start:end], start, end))
    return hits[0] if len(hits) == 1 else None

copies = ('41', '43', '44')
def infer(doc, i, end):
    text = streams[doc]
    for k in range(10, 6, -1):
        left, right = text[max(i-k, 0):i], text[end:end+k]
        if min(len(left), len(right)) < k or not (left + right).isalpha():
            continue
        if any(left not in indexed(d, k) for d in copies if d != doc):
            continue
        values = [bridge(d, left, right) for d in copies if d != doc]
        if all(values) and values[0][0] == values[1][0]:
            return left, right, values
    return None


table = ['gap\tleft\tsupply[?]\tright\tmin_signs\tcopy_1_start\tcopy_2_start']
for doc in copies:
    text = streams[doc]
    for i, ch in enumerate(text):
        if ch != '?':
            continue
        others = [d for d in copies if d != doc]
        result = infer(doc, i, i + 1)
        if result:
            left, right, hits = result
            word = hits[0][0]
            starts = [ref(d, hit[1]) for d, hit in zip(others, hits)]
            table.append('\t'.join([ref(doc, i), left, word, right,
                                    str(minimum(word)), *starts]))

assert len(table) == 9
(ROOT / 'parallel.tsv').write_text('\n'.join(table) + '\n', encoding='utf8')


# Mask individual known emitting positions. Only test whole signs, keeping
# the same flanks and search bounds as for the holes.
for doc in copies:
    counts = Counter()
    i = 0
    while i < len(streams[doc]):
        end = i + 1
        while end < len(labels[doc]) and labels[doc][end] == labels[doc][i]:
            end += 1
        if streams[doc][i].isalpha():
            result = infer(doc, i, end)
            if result:
                counts['match' if result[2][0][0] == streams[doc][i:end] else 'different'] += 1
            else:
                counts['abstain'] += 1
        i = end
    print(doc, counts)
