#!/usr/bin/env python3
"""Apply key.tsv to the transcriptions, one folder per letter.

python3 decode.py          writes <letter>/decryption.txt
python3 decode.py --check  compares with the files
"""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
LETTERS = ('1753jan20', '1753apr3', '1753aug14', '1754may18', '1756feb14')
# marked numbers that call another letter table; the table is named after the sign. Before the first one table "start" is in force.
SWITCH = {'824^': '824^', "348'": "348'", "821'''": "821'''", "857''": "821'''"}


def load_key():
    with open(HERE / 'key.tsv', encoding='utf-8', newline='') as f:
        return {(r['table'], r['code']): r['value'] for r in csv.DictReader(f, delimiter='\t')}


def words(letter):
    """-> [(kind, stretch, [(line, table, code), ...])]; kind: word, open, clear. A stretch is a run of cipher in one table.
    A hooked bar (~) is looked up as a caret: Gronsveld's own hand has both, the clerks' hands only the caret."""
    table, out, run, n, kind = 'start', [], [], 1, 'word'
    for raw in (HERE / letter / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(\d+[RL]\.\d\d): (.*)$', raw)
        for t in re.findall(r'"[^"]*"|\S+', m[2]) if m else []:
            if t == '|':
                n += 1
            elif t[0] == '"':
                out.append(('clear', n, [(m[1], None, t.strip('"'))]))
            elif t in SWITCH:
                table = SWITCH[t]
            else:
                if t[0] == '<':
                    kind = 'open'
                for c in t.strip('<>').rstrip(',').split(','):
                    spelled = c.isdigit() and int(c) < 230
                    run.append((m[1], table if spelled else 'word list', c.replace('~', '^')))
                if not t.endswith(',') and (kind == 'word' or t.endswith('>')):
                    out.append((kind, n, run))
                    run, kind = [], 'word'
    assert not run, run
    return out


def render(letter):
    key, got = load_key(), {}
    for kind, _, w in words(letter):
        by = []
        for label, table, c in w:
            if not by or by[-1][0] != label:
                by.append([label, ''])
            by[-1][1] += c if table is None else f'({c})' if kind == 'open' else key[table, c]
        for i, (label, text) in enumerate(by):
            got.setdefault(label, []).append(('{%s}' % text if kind == 'clear' else text) + ('-' if i < len(by) - 1 else ''))
    head = ('# What the signs give in key.tsv; | between words, {...} clear text, (50) a number without a settled value here, - a word that\n'
            '# goes on in the next line. The table switches are left out.\n')
    return head + ''.join(f"{l}: {' | '.join(v)}\n" for l, v in got.items())


if __name__ == '__main__':
    for letter in LETTERS:
        dest = HERE / letter / 'decryption.txt'
        if '--check' in sys.argv:
            if dest.read_text(encoding='utf-8') != render(letter):
                sys.exit(f'{dest} differs')
        else:
            dest.write_text(render(letter), encoding='utf-8')
    print('OK decryption of', ', '.join(LETTERS))
