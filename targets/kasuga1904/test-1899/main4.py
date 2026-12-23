"""Copies WORDS with the four words published by Tomokiyo turned to flag P, so that score.py leaves them out. python3 main4.py WORDS > OUT"""
import sys
SKIP = {'equissimo', 'proscrever', 'alcovitar', 'acarreto'}
for i, l in enumerate(open(sys.argv[1], encoding='utf-8').read().splitlines()):
    x = (l.split('\t') + [''] * 6)[:6]
    if i and x[2].split('>')[-1].strip().lower() in SKIP: x[5] = 'P'
    print('\t'.join(x))
