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
SWITCH = {"146'": 'T146', "570'": 'T353', '910-': 'T910'}   # numbers that call a letter table
# letter -> (page halves, table in force before the first switch)
DOCS = {'calmette-1753aug28': (('147R',), 'T353'), 'calmette-1753mar6': (('6R', '7L'), None)}


def load_key():
    with open(HERE / 'key.tsv', encoding='utf-8', newline='') as f:
        return {(r['code'], r['table']): r['value'] for r in csv.DictReader(f, delimiter='\t')}


def lines(doc):
    for raw in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'((\w+)\.\d\d): (.*)$', raw)
        if m and m[2] in DOCS[doc][0]:
            yield m[1], re.findall(r'"[^"]*"|\S+', m[3])


def words(doc):
    """-> [(kind, [(line, code, value), ...])]; kind: word, clear, torn (part of the word or its mark is lost), gap (tear; value = words
    lost, counted in the clear text of the register). The switch numbers are left out."""
    key, table, out, run = load_key(), DOCS[doc][1], [], []
    for label, toks in lines(doc):
        for t in toks:
            if t[0] == '"':
                out.append(('clear', [(label, None, t.strip('"'))]))
                continue
            if t[0] == '[':
                out.append(('gap', [(label, None, int(t[1:-1]))]))
                continue
            if t in SWITCH:
                table = SWITCH[t]
                continue
            kind, t = ('torn', t[1:-1]) if t[0] == '<' else ('word', t)
            for c in t.rstrip(',').split(','):
                letters = re.fullmatch(r'\d+_?', c) and int(c.rstrip('_')) <= 240
                run.append((label, c, key[(c.rstrip('_'), table)] if letters else key[(c, 'code book')]))
            if not t.endswith(','):
                out.append((kind, run))
                run = []
    assert not run
    return out


def render():
    got = {}
    for doc in DOCS:
        for kind, w in words(doc):
            by = []
            for label, code, value in w:
                if not by or by[-1][0] != label:
                    by.append([label, ''])
                by[-1][1] += str(value)
            for i, (label, text) in enumerate(by):
                text = {'clear': '{%s}', 'torn': '<%s>', 'gap': '[torn %s]', 'word': '%s'}[kind] % text
                got.setdefault(label, []).append(text + ('-' if i < len(by) - 1 else ''))
    head = ('# What the signs of transcription.txt give in key.tsv, unedited; | between words, {...} clear text, - a word that goes on in the\n'
            '# next line, <...> what is left of a torn word, [torn n] n words lost in a tear.\n'
            '# Wrong words come from marks or figures that are wrong or missing: see slips.tsv.\n')
    return head + ''.join(f"{l}: {' | '.join(v)}\n" for l, v in got.items())


if __name__ == '__main__':
    dest = HERE / 'decryption.txt'
    if '--check' in sys.argv:
        if dest.read_text(encoding='utf-8') != render():
            sys.exit('decryption.txt differs')
        print('OK decryption.txt')
    else:
        dest.write_text(render(), encoding='utf-8')
