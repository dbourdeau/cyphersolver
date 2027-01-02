#!/usr/bin/env python3
"""Apply key.tsv to the transcriptions, one folder per letter.

python3 decode.py          writes <letter>/decryption.txt
python3 decode.py --check  compares with the files, and with the words of words.tsv

Each letter is read with the values that had been time-stamped before the office's sheet of that letter was opened
(letters.tsv, key_state; key.tsv, state and earlier). State 0 is the sealed key of 1747 and 1748 alone.
"""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def table(name):
    with open(HERE / name, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


LETTERS = {r['letter']: int(r['key_state']) for r in table('letters.tsv')}


def load_key(state):
    """values as they stood at that state"""
    key = {}
    for r in table('key.tsv'):
        have = [(int(m[2]), m[1]) for m in re.finditer(r'(.*?) \(state (\d)\)(?:; )?', r['earlier'])]
        if r['state']:
            have.append((int(r['state']), r['value']))
        have = [v for s, v in sorted(have) if s <= state]
        if have:
            key[r['code']] = have[-1]
    return key


def signs(letter):
    """-> [(line, sign or None, clear text)]"""
    out = []
    for raw in (HERE / letter / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(\d+[RL]\.\d\d): (.*)$', raw)
        for t in re.findall(r'"[^"]*"|\S+', m[2]) if m else []:
            out.append((m[1], None, t.strip('"')) if t[0] == '"' else (m[1], t.rstrip('.,;:'), ''))
    return out


def words(letter):
    """-> [(row of words.tsv or None, line, [signs], clear text)]"""
    rows = iter([r for r in table('words.tsv') if r['letter'] == letter])
    out, left = [], 0
    for line, sign, clear in signs(letter):
        if sign is None and left:
            continue
        if sign is None:
            out.append((None, line, [], clear))
            continue
        if not left:
            row = next(rows)
            assert row['line'] == line, (row, line, sign)
            left = int(row['signs'])
            out.append((row, line, [], ''))
        out[-1][2].append(sign)
        left -= 1
    assert not left and next(rows, None) is None
    return out


def spelled(sign, value):
    return value if sign.isdigit() and int(sign) <= 200 and len(value) <= 2 else f'<{value}>'


def given(key, sg):
    return ''.join(spelled(s, key[s]) if s in key else f'<?{s}>' for s in sg)


def render(letter):
    key, got = load_key(LETTERS[letter]), {}
    for row, line, sg, clear in words(letter):
        text = '{' + clear + '}' if row is None else given(key, sg)
        if row is not None:
            assert text == row['key_gives'], (letter, line, text, row['key_gives'])
        got.setdefault(line, []).append(text)
    head = ('# What the signs give in key.tsv, word by word; a word stands in the line where it begins. <...> = a word of the (Dutch) list,\n'
            '# <?814> = a number without a value, {...} = clear text.\n')
    return head + ''.join(f"{line}: {' | '.join(v)}\n" for line, v in got.items())


if __name__ == '__main__':
    for letter in LETTERS:
        dest = HERE / letter / 'decryption.txt'
        if '--check' in sys.argv:
            if dest.read_text(encoding='utf-8') != render(letter):
                sys.exit(f'{dest} differs')
        else:
            dest.write_text(render(letter), encoding='utf-8')
    print('OK decryption of', len(LETTERS), 'letters')
