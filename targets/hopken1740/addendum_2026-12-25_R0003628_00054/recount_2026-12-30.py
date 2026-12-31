#!/usr/bin/env python3
"""Recount of image R0003628_00054 after the rule of PR #4889 (gloss on the duplicate, image 00051).

Checks that the groups of each listed word stand on the line given and that key.tsv gives
there what the list says, then prints the counts. The 101 cipher words and the seven holes are
the maintainers' count of 25 Dec 2026. Run: python3 -I recount_2026-12-30.py
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
WORDS, HOLES = 101, 7


def main():
    key, lines = {}, {}
    for l in open(HERE / 'key.tsv', encoding='utf-8'):
        c = l.rstrip('\n').split('\t')
        if c[0].isdigit():
            key[c[0]] = c[1]
    for l in open(HERE / 'transcription.txt', encoding='utf-8'):
        if l[:1] != '#' and ':' in l:
            name, body = l.split(':', 1)
            lines[name] = re.sub(r'\[[^]]*\]', '|', body).split()
    with open(HERE / 'clear_words_2026-12-30.tsv', encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    assert len(rows) == HOLES
    for r in rows:
        assert f" {r['groups']} " in f" {' '.join(lines[r['line']])} ", r['word']
        got = ''.join(key.get(g, f'<{g}>') for g in r['groups'].split())
        assert got == r['key_gives'], (r['word'], got)
    yes = [r['word'] for r in rows if r['counted'] == 'yes']
    no = [r['word'] for r in rows if r['counted'] != 'yes']
    read = WORDS - HOLES + len(yes)
    print(f'{WORDS} cipher words; key alone {WORDS - HOLES} ({(WORDS - HOLES) / WORDS:.4f}); '
          f'glossed on the duplicate {len(yes)} ({", ".join(yes)}); read {read} ({read / WORDS:.4f}); '
          f'still open: {", ".join(no)}')


if __name__ == '__main__':
    main()
