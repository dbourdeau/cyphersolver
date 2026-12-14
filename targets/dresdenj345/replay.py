"""Dresden continuation replay and adapter for docs/_replay.py.

Run directly to check the three complete literal tables and repeat the frozen
function-word diagnostic. The repository adapter aligns the admitted literal
values, with doubtful positions represented as holes.
"""

from collections import Counter
from pathlib import Path
import csv
import hashlib
import io
import random
import re

HERE = Path(__file__).resolve().parent
CONTINUATION = HERE / 'continuation'
PAIRS = (
    ('transcription_frozen.tsv', 'literal.tsv'),
    ('post_key_transcription.tsv', 'literal_supplement.tsv'),
    ('verso.tsv', 'verso_literal.tsv'),
)
DIVIDED = False  # Red slash marks can divide words and can also group words.
POLYPHONY = {}
SOURCES = {
    'key': 'key.tsv',
    'transcription': ', '.join(f'continuation/{source}' for source, _ in PAIRS),
    'reading': ', '.join(f'continuation/{literal}' for _, literal in PAIRS),
}
GLYPH_TOKEN = re.compile(r'^(?:\d|\?)')
ALTERNATIVE = re.compile(r'\[[^\]]+\]')


def rows(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def key_values():
    values = {row['proxy']: row['value'] for row in rows(HERE / 'key.tsv')}
    bridge = rows(CONTINUATION / 'glyph_bridge.tsv')
    if len(bridge) != len(values) or {row['proxy'] for row in bridge} != values.keys():
        raise ValueError('The glyph bridge must cover the filed alphabet exactly.')
    return {row['glyph']: values[row['proxy']] for row in bridge}


def decode_token(token, key):
    if not GLYPH_TOKEN.match(token):
        return token
    values = []
    for part in token.split('.'):
        alternatives = [key[g.removesuffix('i')] if g != '?' else '?' for g in part.split('|')]
        values.append(alternatives[0] if len(alternatives) == 1 else '[' + '|'.join(alternatives) + ']')
    return ''.join(values)


def render(transcription, key):
    stream = io.StringIO(newline='')
    writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
    writer.writerow(('folio', 'line', 'ink', 'literal'))
    for row in transcription:
        decoded = ' '.join(decode_token(token, key) for token in row['physical_glyphs'].split())
        writer.writerow((row['folio'], row['line'], row['ink'], decoded))
    return stream.getvalue().encode('utf-8')


def label(row):
    return f"{row['folio']}.{row['line']}"


def mechanical():
    key = key_values()
    for transcription, _ in PAIRS:
        for row in rows(CONTINUATION / transcription):
            words = []
            for token in row['physical_glyphs'].split():
                if GLYPH_TOKEN.match(token):
                    words.append([
                        (sign, key[sign.removesuffix('i')].replace('ſ', 's'))
                        if sign != '?' and '|' not in sign else (sign, None)
                        for sign in token.split('.')
                    ])
            yield label(row), words


def reading():
    result = {}
    for _, literal in PAIRS:
        for row in rows(CONTINUATION / literal):
            parts = (part for part in row['literal'].split()
                     if part not in {'/', '//'} and not part.startswith('@'))
            literal_letters = ' '.join(parts).replace('ſ', 's').replace('?', '#')
            result[label(row)] = ALTERNATIVE.sub('#', literal_letters)
    return result


def score(transcription, key, vocabulary):
    counts = Counter()
    for row in transcription:
        parts = row['physical_glyphs'].split()
        for index, part in enumerate(parts):
            left = index == 0 or parts[index - 1] == '/'
            right = index + 1 < len(parts) and parts[index + 1] in {'/', '@DOT', '@DOTS'}
            if left and right:
                word = decode_token(part, key).replace('ſ', 's').lower()
                if word in vocabulary:
                    counts[word] += 1
    return counts


def check_frozen_inputs():
    manifest = CONTINUATION / 'FROZEN_INPUTS.sha256'
    for line in manifest.read_text(encoding='utf-8').splitlines():
        expected, filename = line.split(maxsplit=1)
        actual = hashlib.sha256((CONTINUATION / filename).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f'Frozen input differs: {filename!r}')


def main():
    check_frozen_inputs()
    key = key_values()
    expected_score = (CONTINUATION / 'score.txt').read_text(encoding='utf-8')
    for transcription, literal in PAIRS:
        source = rows(CONTINUATION / transcription)
        if render(source, key) != (CONTINUATION / literal).read_bytes():
            raise ValueError(f'Literal replay differs: {literal!r}')
        print(f'{literal}: {len(source)} lines reproduced')
    groups = list(mechanical())
    flat = [' '.join(sign for word in words for sign, value in word) for _, words in groups]
    if flat != (CONTINUATION / 'positions.txt').read_text(encoding='utf-8').splitlines():
        raise ValueError('The continuation position list differs from the sign tables.')
    values = [value for _, words in groups for word in words for _, value in word]
    if (len(groups), len(values), values.count(None)) != (62, 1806, 7):
        raise ValueError('Row count, sign count or number of uncertain signs has changed.')
    verso = rows(CONTINUATION / 'verso.tsv')
    letters = [g for row in verso for word in row['physical_glyphs'].split()
               if GLYPH_TOKEN.match(word) for g in word.split('.')]
    words = []
    for row in verso:
        parts = row['physical_glyphs'].split()
        words.extend(parts[i] for i in range(1, len(parts)-1)
                     if GLYPH_TOKEN.match(parts[i]) and parts[i-1] == '/'
                     and parts[i+1] in {'/', '@DOT', '@DOTS'})
    vocabulary = set((CONTINUATION / 'score_words.txt').read_text(encoding='utf-8').split())
    def matches(mapping):
        return Counter(w for w in (decode_token(x, mapping).replace('ſ','s').lower()
                                  for x in words) if w in vocabulary)
    rng = random.Random(251508)
    alphabet = list(key.values())
    observed = matches(key)
    controls = [sum(matches(dict(zip(key, rng.sample(alphabet,len(alphabet))))).values()) for _ in range(1000)]
    total = sum(observed.values())
    uncertain = sum('?' in g or '|' in g for g in letters)
    lines = [f'rows={len(verso)} alphabetic_positions={len(letters)} dubious_positions={uncertain} bounded_words={len(words)}',
             f'observed={total} control_max={max(controls)} control_mean={sum(controls)/len(controls):.3f} controls_at_least_observed={sum(n>=total for n in controls)}',
             str(dict(sorted(observed.items())))]
    if lines != (CONTINUATION / 'verso_score.txt').read_text(encoding='utf-8').splitlines() or total < 10 or total <= max(controls):
        raise ValueError('Verso diagnostic failed.')
    print('251v:', lines[1])
    first = rows(CONTINUATION / PAIRS[0][0])
    vocabulary = set((CONTINUATION / 'score_words.txt').read_text(encoding='utf-8').split())
    observed = score(first, key, vocabulary)
    rng = random.Random(1164)
    values = list(key.values())
    controls = [
        sum(score(first, dict(zip(key, rng.sample(values, len(values)))), vocabulary).values())
        for _ in range(1000)
    ]
    total = sum(observed.values())
    report = (
        f'observed={total} control_max={max(controls)} '
        f'control_mean={sum(controls) / len(controls):.3f} '
        f'controls_at_least_observed={sum(value >= total for value in controls)}\n'
        f'{dict(sorted(observed.items()))}\n'
    )
    if report != expected_score or total < 10 or total <= max(controls):
        raise ValueError('Frozen diagnostic differs or misses its criterion.')
    print(report, end='')


if __name__ == '__main__':
    main()
