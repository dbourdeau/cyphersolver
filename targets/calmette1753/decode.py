#!/usr/bin/env python3
"""Apply key.tsv to transcription.txt. The output is what the written signs give in the code book, slips included.

python3 decode.py          writes decryption.txt
python3 decode.py --check  compares with the file
"""
import csv
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SWITCH = "146'"                       # written in line 10; the lines before it are in table 353


def load_key():
    with open(HERE / 'key.tsv', encoding='utf-8', newline='') as f:
        return {(r['code'], r['table']): r['value'] for r in csv.DictReader(f, delimiter='\t')}


def lines():
    for raw in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(147R\.\d\d): (.*)$', raw)
        if m:
            yield m[1], re.findall(r'"[^"]*"|\S+', m[2])


def words():
    """-> [(line, [(line, code, value), ...], ends_word)]; clear text is (line, None, text); the switch is left out."""
    key, table, out, run = load_key(), 'T353', [], []
    for label, toks in lines():
        for t in toks:
            if t[0] == '"':
                out.append([(label, None, t.strip('"'))])
                continue
            if t == SWITCH:
                table = 'T146'
                continue
            for c in t.rstrip(',').split(','):
                number, letters = c.rstrip('_'), re.fullmatch(r'\d+_?', c) and int(c.rstrip('_')) <= 240
                run.append((label, c, key[(number, table)] if letters else key[(c, 'code book')]))
            if not t.endswith(','):
                out.append(run)
                run = []
    assert not run
    return out


def render():
    got = {}
    for w in words():
        by = []
        for label, code, value in w:
            if not by or by[-1][0] != label:
                by.append([label, '', code is None])
            by[-1][1] += value
        for i, (label, text, clear) in enumerate(by):
            if clear:
                text = '{' + text + '}'
            got.setdefault(label, []).append(text + ('-' if i < len(by) - 1 else ''))
    head = ('# What the signs of transcription.txt give in key.tsv, unedited; | between words, {...} clear text, - a word that goes on in the\n'
            '# next line. Wrong words come from marks or figures that are wrong or missing: see slips.tsv.\n')
    return head + ''.join(f"{l}: {' | '.join(v)}\n" for l, v in got.items())


if __name__ == '__main__':
    dest = HERE / 'decryption.txt'
    if '--check' in sys.argv:
        if dest.read_text(encoding='utf-8') != render():
            sys.exit('decryption.txt differs')
        print('OK decryption.txt')
    else:
        dest.write_text(render(), encoding='utf-8')
