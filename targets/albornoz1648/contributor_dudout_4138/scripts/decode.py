#!/usr/bin/env python3
"""Mechanical decode of transcription.txt with the merged K2 + K2b key (key_used_K2_K2b.tsv; K2b wins on duplicates).
Unvalued signs are shown as <sign>; '|' = clear passage, '?' = illegible. Usage: python3 decode.py transcription.txt key_used_K2_K2b.tsv"""
import sys
key = dict(l.rstrip('\n').split('\t') for l in open(sys.argv[2]) if l.strip() and not l.startswith('#'))
for l in open(sys.argv[1]):
    i, t = l.split(' ', 1)
    print(i, ''.join('|' if g == '|' else '?' if g == '?' else key.get(g, '<' + g + '>') for g in t.split()))
