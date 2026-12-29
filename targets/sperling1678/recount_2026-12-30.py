#!/usr/bin/env python3
"""Recount of the letters of 8 and 10 July 1678 after the rule of PR #4889.

Checks that the numbers of each listed word stand in the transcription at the lines given,
that key.tsv gives there what the list says, and that the list has every marked word of the
reading, in the same order. Run: python3 -I recount_2026-12-30.py
"""
import csv
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent


def main():
    key = {}
    for l in open(HERE / 'key.tsv', encoding='utf-8'):
        c = l.rstrip('\n').split('\t')
        if c[0].isdigit():
            key[c[0]] = c[1]
    with open(HERE / 'clear_words_2026-12-30.tsv', encoding='utf-8', newline='') as f:
        clear = list(csv.DictReader(f, delimiter='\t'))
    for text in ('16780708', '16780710'):
        src = {}
        for l in open(HERE / f'transcription_{text}.txt', encoding='utf-8'):
            m = re.match(r'(\d{5}[LR]) (L\d\d)\t(.*)', l)
            if m:
                src[f'{m[1]} {m[2]}'] = re.sub(r'\[PLAIN:[^]]*\]', '|', m[3])
        body = ' '.join(l for l in open(HERE / f'reading_{text}.txt', encoding='utf-8') if l[:1] not in '#<')
        words = re.sub(r'⟨[^⟩]*⟩', ' ', body).replace('.', ' ').split()
        marked = [re.sub(r'[\[\]?]', '', w) for w in words if '[' in w]
        rows = [r for r in clear if r['text'] == text]
        assert marked == [r['word'] for r in rows], (text, marked)
        for r in rows:
            leaf, span = r['line'].split(' ')
            joined = ' '.join(src[f'{leaf} {x}'] for x in span.split('-'))
            assert f" {r['numbers']} " in f' {joined} ', (text, r['word'], 'numbers')
            got = ''.join(key.get(n, f'<{n}>') for n in r['numbers'].split())
            assert got == r['key_gives'], (text, r['word'], got)
        n, yes = len(words), sum(r['counted'] == 'yes' for r in rows)
        still = [r['word'] for r in rows if r['counted'] != 'yes']
        print(f'{text}: {n} cipher words; key alone {n - len(rows)}; chancery\'s words {yes}; '
              f'read {n - len(still)} ({(n - len(still)) / n:.4f}); still open: {", ".join(still) or "none"}')


if __name__ == '__main__':
    main()
