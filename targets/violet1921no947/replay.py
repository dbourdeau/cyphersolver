"""Rebuild four positional hypotheses, apply B's order and check the edition."""
import argparse
import csv
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
EVIDENCE = HERE / 'evidence'
DOC = HERE / '6712'
sys.path.insert(0, str(EVIDENCE))
from build_trials import P6_REREADS, TRIALS, splice

ROMAN = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
CYRILLIC = 'АБЦДЕФГХИЖКЛМНОПЬРСТУВЮXЫЗ'
GLYPHS = dict(zip(ROMAN, CYRILLIC))
GLYPHS.update({'SCH': 'СЧ', 'CH': 'Ч', 'SH': 'Ш', 'SC': 'Щ', 'IA': 'Я', '?': '?'})
UNITS = re.compile(r'SCH|CH|SH|SC|IA|[A-Z?]')


def read(path):
    return path.read_text(encoding='utf-8')


def compact(path):
    return ''.join(read(path).split())


def tsv(path):
    with path.open(encoding='utf-8') as source:
        return list(csv.DictReader(source, delimiter='\t'))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def trial_streams():
    original = read(EVIDENCE / 'typescript-first.txt').split()
    assert len(original) == 174 and sum(map(len, original)) == 864
    p6 = [P6_REREADS.get(i, group) for i, group in enumerate(original, 1)]
    assert p6 == read(DOC / 'typescript-p06.txt').split()
    streams = {}
    for name, (include_slot, keep_repeat) in TRIALS.items():
        table = tsv(EVIDENCE / f'map-{name}.tsv')
        rows = list(splice(p6, include_slot, keep_repeat))
        expected_path = DOC / 'ciphertext.txt' if name == '907-b' else EVIDENCE / f'trial-{name}.txt'
        expected_groups = read(expected_path).split()
        assert [r[0] for r in rows] == expected_groups
        assert len(table) == len(rows)
        stream = ''.join(expected_groups)
        assert len(stream) == int(name[:3]) and expected_groups[-1] == 'PQ'
        assert re.fullmatch('[A-Z?]+', stream)
        start = 1
        for i, ((masked, hypothetical, typed, station, note), row) in enumerate(zip(rows, table), 1):
            assert len(masked) == len(hypothetical)
            assert all(a == '?' or a == b for a, b in zip(masked, hypothetical))
            end = start + len(masked) - 1
            assert list(row.values()) == [str(i), str(start), str(end), masked,
                                          hypothetical, typed, station, note]
            start = end + 1
        if name.startswith('907'):
            assert compact(EVIDENCE / f'trial-{name}-filled.txt') == ''.join(row[1] for row in rows)
        assert compact(EVIDENCE / 'search' / 'streams' / f'6712{name}.txt') == stream
        streams[name] = stream
        print(f'Trial {name}: {len(rows)} groups, {len(stream)} positions, {stream.count("?")} masks')
    return streams


def position_map(length, order):
    width = len(order)
    assert sorted(order) == list(range(width))
    rows, long_columns = divmod(length, width)
    starts = [0] * width
    used = 0
    for column in sorted(range(width), key=order.__getitem__):
        starts[column] = used
        used += rows + int(column < long_columns)
    assert used == length
    positions = [starts[i % width] + i // width for i in range(length)]
    assert sorted(positions) == list(range(length))
    return positions


def read_again(stream, record, key):
    order = key['wire_block_for_each_plain_column_zero_based']
    assert len(order) == key['width'] == record['width'] == 28
    assert order == record['order']
    mapping = position_map(len(stream), order)
    assert mapping == record['position_map']
    plain = ''.join(stream[i] for i in mapping)
    inverse = ['?'] * len(stream)
    for cipher_pos, letter in zip(mapping, plain):
        inverse[cipher_pos] = letter
    assert ''.join(inverse) == stream == record['stream']
    assert plain == compact(DOC / 'decryption.txt') == record['plaintext']
    assert len(plain) == record['positions'] == 907 and plain.count('?') == record['unknown'] == 16
    assert all(len(line) == 28 for line in read(DOC / 'decryption.txt').splitlines()[:-1])
    print('Width and inverse exact on 907 positions, including 16 masks')
    print('Unknown positions:', ' '.join(str(i) for i, x in enumerate(plain, 1) if x == '?'))
    return plain


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            new.append(min(row[j] + 1, new[-1] + 1, row[j - 1] + (x != y)))
        row = new
    return row[-1]


def verify_edition(plain):
    parts = [chunk.splitlines() for chunk in read(EVIDENCE / 'WORDS.txt').strip().split('\n\n')]
    spans = [[line.split() for line in part if line.strip() and not line.startswith('#')]
             for part in parts]
    flat = [row for chunk in spans for row in chunk]
    aligned = tsv(EVIDENCE / 'ALIGNMENT.tsv')
    assert len(flat) == len(aligned)
    counts = Counter()
    start = 1
    for (observed, preferred, russian, label), line in zip(flat, aligned):
        end = start + len(observed) - 1
        preferred = observed if preferred == '=' else preferred
        result = label if label in {'gap', 'marker'} else label + ('-exact' if observed == preferred else '-emended')
        assert observed == plain[start - 1:end]
        assert list(line.values())[:6] == [str(start), str(end), observed, preferred, russian, result]
        if preferred != '-':
            assert int(line['edit_count']) == edit_distance(observed, preferred)
        counts[result] += 1
        start = end + 1
    assert start - 1 == len(plain)
    expected = Counter({'word-exact': 66, 'word-emended': 40, 'candidate-emended': 4,
                        'protocol-exact': 3, 'protocol-emended': 5, 'abbr-emended': 3,
                        'marker': 19, 'gap': 1})
    assert counts == expected
    latin = [' '.join(row[0] for row in chunk) for chunk in spans if chunk]
    russian = [' '.join(''.join(GLYPHS[x] for x in UNITS.findall(row[0]))
                        for row in chunk) for chunk in spans if chunk]
    assert '\n\n'.join(latin) + '\n' == read(DOC / 'strict-latin.txt')
    assert '\n\n'.join(russian) + '\n' == read(DOC / 'strict-ru.txt')
    assert counts['word-exact'] + counts['word-emended'] + counts['candidate-emended'] == 110
    profile = json.loads(read(HERE / 'profile.json'))
    outcome = profile['outcome']
    row = outcome['texts'][0]
    assert (row['cipher_words'], row['holes'], row['read_share'], outcome['fraction_read']) == (110, 44, 0.6, 0.6)
    print('Lexical coverage: 66 exact of 110 occurrences, 44 emended or conjectural')
    print('Separate: 3 of 8 protocol spans exact, 3 emended abbreviations, 19 X spans and 1 stray T')
    print('Strict Latin and mechanical Cyrillic views verified')


def verify_alternatives(plain):
    checked = tsv(EVIDENCE / 'ALTERNATIVE_RESULTS.tsv')
    cases = tsv(EVIDENCE / 'ALTERNATIVES.tsv')
    expected = []
    for case in cases:
        raw = case['source']
        start = plain.index(raw) + 1
        assert plain.count(raw) == 1
        for candidate in ('preferred', 'alternative'):
            test = case[candidate]
            if test:
                expected.append([case['label'], str(start), str(start + len(raw) - 1),
                                 raw, test, str(edit_distance(raw, test))])
    assert [list(row.values()) for row in checked] == expected
    print(f'Edit counts verified for {len(checked)} comparisons, including tied alternatives')


def verify_scores(record, fits):
    scores = {int(row['trial']): float(row['score']) for row in tsv(EVIDENCE / 'search' / 'scores.tsv')}
    assert [scores[i] for i in range(20)] == [record['trial_score'], *record['control_scores']]
    assert scores[0] > max(scores[i] for i in scores if i)
    if fits:
        rows = [row.split('\t') for row in read(fits).splitlines()]
        assert len(rows) == 20 and {int(row[1]) for row in rows} == set(scores)
        for name, trial, width, score, order, plain in rows:
            assert name == record['name'] and int(width) == record['width']
            assert abs(float(score) - scores[int(trial)]) < 0.00001
            if int(trial) == 0:
                assert list(map(int, order.split(','))) == record['order']
                assert plain == record['plaintext']
    print(f'Selected fit {scores[0]:.6f}; strongest of 19 same-width shuffled refits {max(scores[i] for i in scores if i):.6f}')
    print('Recomputed 20 fit scores, order and output checked' if fits else 'Archived scores checked against fit record')


# The repository's generic replay can also compare the strict Latin display.
DIVIDED = False
SOURCES = {'key': 'key.json', 'transcription': '6712/ciphertext.txt',
           'reading': '6712/strict-latin.txt'}


def mechanical():
    stream = compact(HERE / SOURCES['transcription'])
    order = json.loads(read(HERE / SOURCES['key']))['wire_block_for_each_plain_column_zero_based']
    indices = iter(position_map(len(stream), order))
    words = []
    for span in read(HERE / SOURCES['reading']).split():
        word = []
        for _ in span:
            i = next(indices)
            letter = stream[i]
            word.append((str(i + 1), letter if letter != '?' else None))
        words.append(word)
    assert next(indices, None) is None
    return [('6712', words)]


def reading():
    return {'6712': read(HERE / SOURCES['reading']).replace('?', '[...]')}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fits', type=Path, help='check raw C++ replay output as well')
    parser.add_argument('--model', type=Path, help='check the rebuilt weight-file digest')
    args = parser.parse_args()
    if args.model:
        assert sha(args.model) == '652fda4e9fc7105b1afcfc4b7ab52ef19d8b476171c51a4e52efc3ed791bcb0c'
        print('Model digest matches the recovered run')
    streams = trial_streams()
    fit = json.loads(read(EVIDENCE / 'fit-record.json'))
    key = json.loads(read(HERE / 'key.json'))
    plain = read_again(streams['907-b'], fit, key)
    verify_edition(plain)
    verify_alternatives(plain)
    verify_scores(fit, args.fits)


if __name__ == '__main__':
    main()
