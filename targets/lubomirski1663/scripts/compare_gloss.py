#!/usr/bin/env python3
"""Decode R7519 line by line with its key and compare each line with the period gloss written over it.
Run from the folder: python3 scripts/compare_gloss.py transcription/R7519.txt key/key.tsv"""
import sys, re, unicodedata, difflib
T, K = sys.argv[1], sys.argv[2]
key = {l.split('\t')[0]: l.split('\t')[1] for l in list(open(K, encoding='utf8'))[1:]}
def fold(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if c.isascii() and c.isalpha())
    return s.replace('j', 'i').replace('v', 'u').replace('y', 'i')
tot = agree = groups = unk = 0; A = B = ''
for l in open(T, encoding='utf8'):
    if l[0] == '#': continue
    lab, c, g = l.rstrip('\n').split('|')
    out = ''
    for t in re.findall(r'\{[^}]*\}|\[hole\]|\S+', c):
        if t[0] in '{[': continue
        groups += 1; v = key.get(t)
        if v is None: unk += 1; out += '?'; continue
        out += v
    g2 = re.sub(r'\[[^\]]*\]', '', g)
    a, b = fold(out), fold(g2)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False); m = sum(x.size for x in sm.get_matching_blocks())
    tot += len(a); agree += m; A += a; B += b
    if a != b: print(f'{lab:7s} key: {a}\n        gloss: {b}')
print(f'\n{groups} groups; {unk} with no key value; decoded letters {tot}, of which {agree} match the gloss in order ({100*agree/tot:.1f}%). Clear syllables in braces left out of both.')
sm = difflib.SequenceMatcher(None, A, B, autojunk=False); m = sum(x.size for x in sm.get_matching_blocks())
print(f'Whole letter, lines joined (the glossator often writes a word over the line where it ends): {m} of {len(A)} decoded letters match the gloss in order ({100*m/len(A):.1f}); gloss letters {len(B)}.')
