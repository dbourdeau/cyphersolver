# -*- coding: utf-8 -*-
"""Decode the three cipher groups of catalogue 11928 with Bauman's poem square.

Each fraction a.b = row a, column b.  A figure above 10 is reduced to 1..10
(the writer could use the second or third ten: 15.5 = 5.5, 4.18 = 4.8).
The table is in key.tsv (Sinelnikov's reconstruction); transcription.txt holds
the 17 fractions as segmented in the 1969 edition.

Usage: python verify.py
"""
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
H = os.path.dirname(os.path.abspath(__file__))


def load_key():
    K = {}
    for ln in open(os.path.join(H, 'key.tsv'), encoding='utf-8'):
        if ln.startswith('#') or ln.startswith('row'):
            continue
        p = ln.rstrip('\n').split('\t')
        row = int(p[0])
        for col, ch in enumerate(p[1:13], 1):
            K[(row, col)] = ch
    return K


def reduce10(n):
    return ((n - 1) % 10) + 1


def main():
    K = load_key()
    lines = [l.strip() for l in open(os.path.join(H, 'transcription.txt'), encoding='utf-8')
             if l.strip() and not l.startswith('#')]
    expected = ['димки', 'бакун', 'комитет']
    words = []
    total = 0
    for i, line in enumerate(lines, 1):
        letters = []
        print('group %d:' % i)
        for tok in line.split():
            total += 1
            a, b = map(int, tok.split('.'))
            ra, rb = reduce10(a), reduce10(b)
            ch = K.get((ra, rb), '.')
            letters.append(ch.lower())
            print('  %-6s -> row %2d, col %2d -> %s' % (tok, ra, rb, ch))
        w = ''.join(letters)
        words.append(w)
        print('  word: %s' % w)
    print('fractions: %d' % total)
    print('words: %s' % ', '.join(words))
    print('expected by the 1969 edition (stem as enciphered): %s' % ', '.join(expected))
    ok = words == expected
    print('MATCH: %s' % ok)
    if not ok:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
