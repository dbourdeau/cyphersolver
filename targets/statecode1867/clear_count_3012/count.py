#!/usr/bin/env python3
"""The holes of the cables "read in part" beside the clear text of the time (rule of issue #4889).

A hole is filled from one of two places, kept apart in clear_words.tsv:
  print   the word stands in print.txt (the Department's own print of the same cable) at that place, between the same words
  folder  the word is the one that this folder's group table and reading file take from the clear copy named in cables.tsv, or
          that the clerk wrote on the sheet; we have not seen that copy
STAY lists the holes that no clear text fills.

usage: python3 -I count.py          writes clear_words.tsv and prints the counts
       python3 -I count.py --check  fails if clear_words.tsv differs
"""
import csv, math, pathlib, re, sys
from difflib import SequenceMatcher
H = pathlib.Path(__file__).resolve().parent; T = H.parent
IDS = '''seward_1867-09-03_received yeaman_1867-10-26 seward_1868-10-05_sent johnson_1868-11-12 johnson_1868-12-18
johnson_1869-01-12 johnson_1869-01-15 johnson_1869-03-27 johnson_1869-04-06 hale_1869-04-07 hale_1869-05-25 sickles_1870-04-20
washburne_1870-08-30 washburne_1870-09-03 jay_1873-03-03_received'''.split()
STAY = {('johnson_1868-11-12', 'kgl'): 'proposed by this folder; the Department and the print leave the group out',
        ('washburne_1870-08-30', 'uv'): 'the clear of the time has "army"',
        ('washburne_1870-08-30', 'W'): 'the Department has "Am"; the other clear copy, No. 288, not seen'}
NUM = {'375': 'three seventy five', '14th': 'fourteenth', 'cannot': 'can not'}
norm = lambda s: re.sub(r'[^a-z]', '', s.lower())
def words(s): return [norm(w) for x in re.findall(r"[\w’']+", s) for w in NUM.get(x, x).split()]
def rows(p): return list(csv.DictReader((l for l in open(p, encoding='utf-8') if l[0] != '#'), delimiter='\t', quoting=csv.QUOTE_NONE))
PRINT = {}
for l in open(H / 'print.txt', encoding='utf-8'):
    if l[0] != '#':
        i, where, text = l.strip().split(' | '); PRINT[i] = (where, words(text))
CLEAR = {t.split(':')[1]: c for c in rows(T / 'cables.tsv') for t in c['texts'].split()}

out = ['text\treceived\tword\tby\tsource or reason']; res = []
for i in IDS:
    r = rows(T / f'groups_{i}.tsv')
    seq = [''.join(map(norm, (x['word'] or x['received']).split())) for x in r]
    where, clear = PRINT.get(i, ('', []))
    # one word per group; a group whose word is two words (United States) is joined on both sides
    joined = ' '.join(clear).replace('united states', 'unitedstates').split()
    at = {}
    for a, b, n in SequenceMatcher(None, seq, joined, autojunk=False).get_matching_blocks():
        for k in range(n): at[a + k] = b + k
    groups = [k for k, x in enumerate(r) if x['state'] != 'clear']; key = [k for k in groups if r[k]['state'] == 'as sent']
    c = {'print': 0, 'folder': 0}
    for k in groups:
        if k in key: continue
        x = r[k]; why = STAY.get((i, x['received']))
        near = k in at and all(any(j in at and 0 < s * (at[j] - at[k]) <= 5 for j in range(k + s, k + 4 * s, s) if 0 <= j < len(r)) or not 0 <= k + s < len(r) or at[k] + s in (-1, len(joined)) for s in (-1, 1))   # nothing to compare where the cable or the print ends
        if why: by = 'hole'
        elif near: by, why = 'print', where; c['print'] += 1
        elif x['state'] == 'corrected on the sheet': by, why = 'folder', 'written on the sheet at the time'; c['folder'] += 1
        else: by, why = 'folder', CLEAR[i]['clear_text'] + ' (' + CLEAR[i]['images'] + ')'; c['folder'] += 1
        out.append('\t'.join((i, x['received'], x['word'], by, why)))
    n = len(groups); a, b = len(key) + c['print'], len(key) + c['print'] + c['folder']
    need = lambda v: v >= .95 * n or (n < 40 and n - v <= 2)
    res.append((i, n, len(key), a, b, need(a), need(b)))
text = '\n'.join(out) + '\n'; p = H / 'clear_words.tsv'
print('%-28s %6s %5s %12s %12s  bar' % ('text', 'groups', 'key', '+ print', '+ all clear'))
for i, n, k, a, b, pa, pb in res: print('%-28s %6d %5d %5d %.3f %6d %.3f  %s' % (i, n, k, a, a / n, b, b / n, 'passes with the print' if pa else 'passes with the clear named in the folder' if pb else 'does not pass'))
if '--check' in sys.argv: sys.exit(p.read_text(encoding='utf-8') != text)
p.write_text(text, encoding='utf-8')
