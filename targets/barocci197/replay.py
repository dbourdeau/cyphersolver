#!/usr/bin/env python3
"""Replay the Barocci 197 collation and expose strict word spans to the DB checker."""
from csv import DictReader
import json
from pathlib import Path
import re
import unicodedata

HERE = Path(__file__).resolve().parent
DIVIDED = False
SOURCES = {'key': 'key.txt', 'transcription': 'cipher.txt', 'reading': 'reading.md',
           'alignment': 'evidence/WORDS.tsv'}
# One ASCII character per Greek letter for docs/_replay.py, whose comparison is ASCII-only.
GREEK = 'αβγδεζηθικλμνξοπρστυφχψω'
ASCII = str.maketrans(GREEK, 'abgdezhqiklmncoprstufxyw')


def contents(name):
    return (HERE / name).read_text(encoding='utf-8')


def table(name):
    with (HERE / name).open(encoding='utf-8') as source:
        return list(DictReader(source, delimiter='\t'))


def fold(word):
    return ''.join(c for c in unicodedata.normalize('NFD', word.lower())
                   if not unicodedata.combining(c)).replace('ς', 'σ')


def key():
    rows = re.findall(r'^[α-ωϛϟϡ]{9}$', contents('key.txt'), re.M)
    assert len(rows) == 3 and len(set(''.join(rows))) == 27
    return {ch: value for row in rows for ch, value in zip(row, reversed(row))}


def collation():
    records = table('evidence/COLLATED.tsv')
    lines = [''.join(r['glyphs'].split()) for r in records]
    assert [int(r['line']) for r in records] == list(range(1, 15))
    assert lines == contents('cipher.txt').splitlines()
    doubts = {(int(r['line']), int(p))
              for r in records for p in r['doubt_positions'].split(',') if p}
    return lines, doubts


def words():
    lines, doubts = collation()
    alphabet = key()
    records = table('evidence/WORDS.tsv')
    edition = [word.rstrip('.') for word in contents('reading.md').split()]
    assert len(edition) == len(records)
    used = []
    for i, (record, token) in enumerate(zip(records, edition), 1):
        positions = []
        for span in record['spans'].split(','):
            line, first, last = re.fullmatch(r'(\d+):(\d+)(?:-(\d+))?', span).groups()
            positions.extend((int(line), p) for p in range(int(first), int(last or first) + 1))
        signs = [lines[n - 1][p - 1] for n, p in positions]
        assert ''.join(alphabet[sign] for sign in signs) == fold(record['word']), record
        exact = not any(p in doubts for p in positions)
        assert exact == (record['exact'] == 'yes'), record
        assert token == (record['word'] if exact else '[?' + record['word'] + ']'), record
        used.extend(positions)
        yield str(i), token, [(sign, alphabet[sign] if pos not in doubts else None)
                              for pos, sign in zip(positions, signs)], exact
    assert used == [(n, p) for n, line in enumerate(lines, 1) for p in range(1, len(line) + 1)]


def mechanical():
    """Adapter. The six uncertain source positions are absent from the strict values."""
    for label, _, pairs, _ in words():
        yield label, [[(sign, value.translate(ASCII) if value else None)
                       for sign, value in pairs]]


def reading():
    return {label: fold(token).translate(ASCII) for label, token, _, _ in words()}


def main():
    lines, doubts = collation()
    alphabet = key()
    assert [''.join(alphabet[ch] for ch in line) for line in lines] == contents('literal.txt').splitlines()
    prior = [r['cipher'] for r in table('evidence/PRIOR.tsv')]
    assert lines == prior
    aliases = json.loads(contents('frozen/VISUAL_ALIASES.json'))
    blind = [r['glyphs'].split() for r in table('frozen/BLIND.tsv')]
    assert len(blind) == len(lines)
    equal_lengths = sum(len(frozen) == len(final) for frozen, final in zip(blind, lines))
    retained = [blind[0][1:], *blind[1:]]
    matches = sum(aliases.get(a, a) == b for row, line in zip(retained, lines)
                  for a, b in zip(row, line))
    sister = ''.join(table('evidence/SISTER.tsv')[0]['glyphs'].split())
    assert sister == lines[0] + lines[1]
    word_checks = list(words())
    sure = sum(r[3] for r in word_checks)
    count = sum(map(len, lines))
    assert (equal_lengths, matches, count, len(doubts), sure, len(word_checks)) == (12, 46, 66, 6, 8, 11)
    for line in contents('literal.txt').splitlines():
        print(line)
    print(f'{matches}/{count} blind positional identifications, {equal_lengths}/14 original line lengths')
    print(f'{len(doubts)} uncertain sign positions in the collation')
    print(f'{sure}/{len(word_checks)} exact word slots on f. 669r')
    print('f. 380v corroborates the first name:', ''.join(alphabet[c] for c in sister))


if __name__ == '__main__':
    main()
