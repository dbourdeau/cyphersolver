"""Verify this dossier from the scan transcript and fixed permutation (stdlib only).

Run python3 replay.py to verify every derived file. Pass --output DIR to write
fresh copies of those files for comparison. The script does not fit a key.
"""
import argparse
from collections import Counter
import csv
from functools import lru_cache
from io import StringIO
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent


def tsv(headers, rows):
    output = StringIO(newline='')
    writer = csv.writer(output, delimiter='\t', lineterminator='\n')
    writer.writerow(headers)
    writer.writerows(rows)
    return output.getvalue()


def load_tsv(name):
    with (HERE / name).open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def readout(cipher, order):
    width = len(order)
    assert sorted(order) == list(range(width))
    path = [i for column in order for i in range(column, len(cipher), width)]
    plain = [''] * len(cipher)
    for position, letter in zip(path, cipher):
        plain[position] = letter
    text = ''.join(plain)
    assert ''.join(text[i] for i in path) == cipher
    return text, path


def wrap(text, width):
    return ''.join(text[i:i + width] + '\n' for i in range(0, len(text), width))


def transcribe(key):
    ink, groups = [], []
    for row, line in enumerate((HERE / 'transcription.txt').read_text().splitlines(), 1):
        cell = 1
        for ordinal, group in enumerate(line.split(), 1):
            start = len(ink) + 1
            ink.extend((letter, row, cell + i) for i, letter in enumerate(group))
            groups.append((row, ordinal, start, len(ink), group))
            cell += len(group)
    assert (len(ink), len(groups)) == (482, 98)
    observed = ''.join(c for c, _, _ in ink)
    cut = key['anchor_after_observed_cell']
    ink.insert(cut, ('?', 1, f'after {cut}'))
    anchor = ''.join(c for c, _, _ in ink)
    cells, edits = [], []
    for pos, (c, row, col) in enumerate(ink, 1):
        removed = key['exclude_anchor_positions'].get(str(pos))
        if removed is not None:
            assert c == removed
            edits.append(('exclude', pos, c, row, col, 'fit-selected deletion'))
            continue
        if pos in key['mask_before_anchor_positions']:
            cells.append(('?', None, '', '', 'fit-selected local mask'))
            edits.append(('insert before', pos, '?', row, col, 'fit-selected local mask'))
        status = 'observed'
        if c == '?':
            status = 'image-anchored mask' if pos == cut + 1 else 'uncertain ink letter'
        cells.append((c, pos, row, col, status))
    assert len(cells) == 484
    n = key['masked_group_width']
    for pos in sorted(key['masked_groups_after_adjusted_cells'], reverse=True):
        cells[pos:pos] = [('?', None, '', '', f'fit-selected group {pos // n}')] * n
        edits.append(('insert after adjusted cell', pos, '?' * n, '', '', 'fit-selected group'))
    fitted = ''.join(c for c, *_ in cells)
    assert len(fitted) == 494 and fitted.count('?') == 16
    return observed, anchor, fitted, groups, cells, edits


def operations(observed, candidate, start):
    """One minimal edit path, with diagonal moves preferred on ties."""
    @lru_cache(None)
    def solve(i, j):
        at = start + i
        if i == len(observed):
            return tuple(f'{at - 1}|{at}:+{c}' for c in candidate[j:])
        if j == len(candidate):
            return tuple(f'{at + k}:-{c}' for k, c in enumerate(observed[i:]))
        s, t = observed[i], candidate[j]
        match = () if s == t else (f'{at}:{s}>{t}',)
        return min(match + solve(i + 1, j + 1),
                   (f'{at}:-{s}',) + solve(i + 1, j),
                   (f'{at - 1}|{at}:+{t}',) + solve(i, j + 1), key=len)
    return solve(0, 0)


def word_tables(plain):
    ledger, alternatives, exact = [], [], []
    total = Counter()
    pos = 0
    blocks = [[]]
    for row in load_tsv('words.tsv'):
        token, target, russian, kind = row.values()
        start, pos = pos + 1, pos + len(token)
        assert plain[start - 1:pos] == token
        if target == '=':
            assert '?' not in token
            target = token
        changes = () if target == '-' else operations(token, target, start)
        if kind in {'word', 'protocol'}:
            kind += '-repaired' if changes else '-exact'
        if kind == 'word-exact':
            exact.append(russian)
        total[kind] += 1
        ledger.append((start, pos, token, target, russian, kind,
                       '' if target == '-' else len(changes), ' '.join(changes)))
        if token in {'MY', 'ET?', 'ROSIM', 'DVLYSHIMSTVO'}:
            blocks.append([])
        blocks[-1].append(token)
    assert pos == len(plain)
    for row in load_tsv('alternatives.tsv'):
        label, token, candidate = row.values()
        assert plain.count(token) == 1, token
        start = plain.index(token) + 1
        alternatives.append((label, start, start + len(token) - 1, token, candidate,
                             len(operations(token, candidate, start))))
    literal = '\n\n'.join(' '.join(block) for block in blocks) + '\n'
    assert ''.join(literal.split()) == plain
    glyphs = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'АБЦДЕФГХИЖКЛМНОПЬРСТУВЮXЫЗ'))
    glyphs.update({'SCH': 'СЧ', 'CH': 'Ч', 'SH': 'Ш', 'SC': 'Щ', 'IA': 'Я', '?': '?'})
    cyrillic = re.sub(r'SCH|CH|SH|SC|IA|[A-Z?]', lambda m: glyphs[m[0]], literal)
    return total, exact, ledger, alternatives, literal, cyrillic


def build():
    key = json.loads((HERE / 'key.json').read_text())
    observed, anchor, fitted, groups, cells, edits = transcribe(key)
    order = key['column_readout_order_zero_based']
    assert len(order) == key['width']
    plain, path = readout(fitted, order)
    assert ''.join((HERE / 'evidence/selected-fit.txt').read_text().split()) == plain
    positions = sorted((p + 1, i, *cell) for i, (p, cell) in enumerate(zip(path, cells), 1))
    total, exact, words, alternatives, literal, cyrillic = word_tables(plain)
    holes = total['word-repaired'] + total['guess']
    denominator = len(exact) + holes
    assert (len(exact), denominator, holes) == (23, 68, 45)
    holes += total['gap']
    denominator += total['gap']
    assert (len(exact), denominator, holes) == (23, 71, 48)
    profile = json.loads((HERE / 'profile.json').read_text())['outcome']
    article = profile['texts'][0]
    assert (article['cipher_words'], article['holes']) == (denominator, holes)
    assert abs(profile['fraction_read'] - len(exact) / denominator) < .000001
    assert profile['fraction_read'] == article['read_share']
    short_order = key['published_6714_failed_transfer_order_zero_based']
    return {
        'transcription.tsv': tsv(('body_line', 'line_group', 'observed_first', 'observed_last', 'ink_group'), groups),
        'observed.txt': observed + '\n',
        'anchored.txt': anchor + '\n',
        'fitted-ciphertext.txt': wrap(fitted, 5),
        'fitted-decryption.txt': wrap(plain, 25),
        'observed-w25.txt': wrap(readout(observed, order)[0], 25),
        'anchored-w25.txt': wrap(readout(anchor, order)[0], 25),
        'evidence/observed-w18.txt': wrap(readout(observed, short_order)[0].lower(), 18),
        'evidence/anchored-w18.txt': wrap(readout(anchor, short_order)[0].lower(), 18),
        'positions.tsv': tsv(('plain_pos', 'fitted_cipher_pos', 'letter', 'anchor_pos', 'ink_row', 'ink_cell', 'status'), positions),
        'cipher-edits.tsv': tsv(('action', 'anchor_pos_or_adjusted_cut', 'letter', 'ink_row', 'ink_cell', 'basis'), edits),
        'alignment.tsv': tsv(('start', 'end', 'observed', 'compared', 'russian', 'class', 'edits', 'operations'), words),
        'alternative-results.tsv': tsv(('label', 'start', 'end', 'observed', 'candidate', 'edits'), alternatives),
        'literal-latin.txt': literal,
        'literal-ru.txt': cyrillic,
        'reading-count.txt': (
            f'Observed {len(observed)} positions, anchored {len(anchor)}, fitted {len(plain)}.\n'
            f'Exact {len(exact)} of {denominator} estimated words including three separate gaps, {holes} holes.\n'
            + ', '.join(f'{kind}={count}' for kind, count in sorted(total.items())) + '\n'
            + 'Exact occurrences: ' + ' '.join(exact) + '\n'
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    products = build()
    for name, data in products.items():
        encoded = data.encode('utf-8')
        if args.output:
            destination = args.output / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(encoded)
        elif (HERE / name).read_bytes() != encoded:
            raise SystemExit(f'Replay differs: {name}')
    print(products['reading-count.txt'], end='')
    print(f'{len(products)} derived files reproduced.')


if __name__ == '__main__':
    main()
