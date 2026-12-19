"""Replay the archived table and the entire wire. Run with --write to regenerate the grids."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

D = Path(__file__).resolve().parent
SOURCES = dict(key='key.tsv', transcription='wire.txt', reading='ru.txt')
POLYPHONY = {}
DIVIDED = False  # Count over editorial words, including where divisions have been lost.


def read(name):
    return (D / name).read_text(encoding='utf-8')


key = dict(list(csv.reader(read('key.tsv').splitlines(), delimiter='\t'))[1:])
runs = [r.split() for r in read('wire.txt').split('|')[1::2]]
ledger = list(csv.reader(read('words.tsv').splitlines(), delimiter='\t'))[1:]
assert len(key) == 28 and len(runs) == 10 and sum(map(len, runs)) == 65
assert runs[0][-1] == runs[0][-2] and runs[2][-1] == runs[2][-2]


def decode():
    # Every row owns its original positions, including a pair crossing a group break.
    groups, start = [], 0
    for run, fields in enumerate(runs, 1):
        digits = ''.join(fields)
        positions = [(i, j) for i, f in enumerate(fields, start+1) for j in range(1, len(f)+1)]
        start += len(fields)
        i = 0
        while i < len(digits):
            width = 2
            piece = digits[i:i+width]
            loc = '-'.join('%d.%d' % t for t in positions[i:i+width])
            groups.append((run, i+1, loc, piece, key.get(piece, '?')))
            i += len(piece)
    return groups


def outputs(write=False):
    rows = decode()
    def emit(name, lines):
        text = '\n'.join(lines) + '\n'
        if write:
            (D / name).write_text(text, encoding='utf-8')
        else:
            assert read(name) == text, name
    for name, data in [('decode', rows)]:
        emit(name+'.tsv', ['run\tplace\tgroup.digit\tcode\traw'] +
             ['\t'.join(map(str, row)) for row in data])
        validation = ['# model: ru-caw', '# source: '+name+'.tsv, all fields in order']
        prev = 1
        for run, _, _, code, value in data:
            if run != prev:
                validation.append('break\t?')
            prev = run
            validation.append(code + '\t' + ('-' if value == '/' else value))
        emit('validation'+('' if name == 'decode' else '_'+name)+'.tsv', validation)
    # Every digit and period accounted for, even with a phase change.
    for i, run in enumerate(runs, 1):
        assert ''.join(r[3] for r in rows if r[0] == i) == ''.join(run)
    return rows


def audit(write=False):
    rows = outputs(write)
    shown, units, counts, j = [], [], {}, 0
    for run, source, status, display in ledger:
        counts[status] = counts.get(status, 0)+1
        left = '' if source == '-' else source
        word = []
        while left:
            k, _, _, code, value = rows[j]
            if len(code) == 1 and code.isdigit():
                j += 1
                continue
            assert k == int(run) and left.startswith(value), (j, source, rows[j])
            word.append((code, value))
            left = left[len(value):]
            j += 1
        if display != '-':
            shown.append(display)
        if status == 'literal':
            assert source == display.lower().rstrip('.,')
        elif status == 'hole':
            assert '[' in display
        elif status == 'slip':
            index = display.index('{')
            old = word[index][0]
            assert sum(a != b for a, b in zip(old, '47')) == 1
            assert source[:index]+key['47']+source[index+1:] == display.lower().replace('{+о}', 'о').rstrip('.')
        else:
            assert status in ('boundary', 'extra')
        if status in ('literal', 'hole', 'slip'):
            units.append((word, status, display))
    assert all(len(r[3]) == 1 and r[3].isdigit() for r in rows[j:])
    body = re.sub(r'⟨[^⟩]+⟩', ' ', read('ru.txt'))
    assert re.sub(r'\s+', '', body) == ''.join(shown), body
    assert read('en.txt').strip()
    good = counts['literal'] + counts.get('slip', 0)
    total = good + counts['hole']
    if not write:
        o = json.loads(read('profile.json'))['outcome']
        t, = o['texts']
        assert (t['cipher_words'], t['holes']) == (total, total-good)
        assert t['read_share'] == o['fraction_read'] == round(good/total, 6)
        for line in read('SHA256SUMS.txt').splitlines():
            digest, name = line.split('  ', 1)
            assert hashlib.sha256(read(name).encode('utf-8')).hexdigest() == digest, name
    if __name__ == '__main__':
        print(len(rows), 'rows including residual places,', counts, good, '/', total)
    return units


# The shared checker removes Cyrillic. Transport each letter as two reversible ASCII
# letters. Keep unread words as holes of the actual raw width, including open codes.
def latin(s):
    return ''.join('ab'[i//16] + 'abcdefghklmnopqr'[i%16]
                   for i in (ord(c)-ord('а') for c in s if 'а' <= c <= 'я'))


def mechanical():
    return [(D.name, [[(code, None if value == '?' else latin(value))
                       for code, value in word] for word, _, _ in audit()])]


def reading():
    words = []
    for word, status, display in audit():
        if status == 'hole':
            words.append('#' * sum(1 if v == '?' else len(latin(v)) for _, v in word))
        else:
            words.append(''.join('[' if c == '{' else ']' if c == '}' else latin(c)
                                 for c in display.lower()))
    return {D.name: ' '.join(words)}


if __name__ == '__main__':
    audit('--write' in sys.argv)
