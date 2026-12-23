#!/usr/bin/env python3
"""Apply key.tsv to Hess's music and write decryption_hess1861.txt (unedited key output).

    python3 scripts/decode.py            write the file and print the comparison
    python3 scripts/decode.py --check    exit 1 when the file in the folder differs
"""
import pathlib
import re
import sys

T = pathlib.Path(__file__).resolve().parent.parent


def rows(name):
    ls = [l.rstrip('\n') for l in open(T / name, encoding='utf-8') if l.strip() and l[0] != '#']
    head = ls[0].split('\t')
    return [dict(zip(head, l.split('\t'))) for l in ls[1:]]


KEY = {r['sign']: r['letter'] for r in rows('key.tsv')}
PREDICTED = {r['sign'] for r in rows('key.tsv') if r['status'] == 'predicted'}


def signs(notes):
    """The letter notes of a bar as pitch+length pairs: C5 to G5 only, dots and grace size ignored."""
    return [m.group(1).lower() + m.group(2) for m in re.finditer(r'\b([CDEFG])5:([hqest])', notes)]


def words():
    return [(r['word'], signs(r['notes'])) for r in rows('music_hess1861.tsv') if r['word'] != '-']


def text():
    out = ['# Unedited output of key.tsv on music_hess1861.tsv, one word a bar. Nothing is corrected: Hess\'s slips stand.',
           '# bar\tnotes\tletters the key gives']
    for r in rows('music_hess1861.tsv'):
        if r['word'] != '-':
            s = signs(r['notes'])
            out.append(f"{r['bar']}\t{' '.join(s)}\t{''.join(KEY[x] for x in s)}")
    out += ['#', '# As one line:', ' '.join(''.join(KEY[x] for x in s) for _, s in words())]
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    f = T / 'decryption_hess1861.txt'
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == text()
        print('decryption_hess1861.txt', 'reproduces' if ok else 'DIFFERS')
        sys.exit(not ok)
    f.write_text(text(), encoding='utf-8')
    right = 0
    for w, s in words():
        d = ''.join(KEY[x] for x in s)
        right += d == w
        print(f"{w:13}{' '.join(s):40}{d:14}{'' if d == w else 'differs'}")
    print('words the key gives exactly:', right, 'of', len(words()))
