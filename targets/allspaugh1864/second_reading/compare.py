#!/usr/bin/env python3
"""How far the helper's copy (made by shape, without key or reading) carries the words given by the signs.

    python targets/allspaugh1864/second_reading/compare.py

A sign agrees when the helper's code, or one of the alternatives given for it, has the letter of the key. The helper's
sheet had one name, GAM, for a stem with a bar at the top, so GAM is taken for L or T: the notes tell which way the bar goes.
"""
import csv, pathlib, re, sys
D = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(D.parent))
import decode
SAME = {'GAM': {'L', 'T'}}


def codes(text):
    text = text.replace('(O)', '')
    while re.search(r'\([^()]*\)', text): text = re.sub(r'\([^()]*\)', '', text)
    for s in text.split():
        yield {l for x in re.split(r'[|+]', s) for l in SAME.get(x.strip('?'), {decode.KEY[x.strip('?')]['letter']} if x.strip('?') in decode.KEY else set())}


helper = {}
for r in csv.DictReader(open(D / 'helper_copy.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    if r['line'] != 'margin': helper.setdefault(r['page'], []).extend(codes(r['signs']))
words = {}
for r in csv.DictReader(open(D.parent / 'words.tsv', encoding='utf-8'), delimiter='\t'): words.setdefault(r['page'], []).append(r)
total = good = signs = same = 0; misses = []


def match(want, got):
    """longest common run of agreeing signs, in order: {place in ct/: place in the copy}"""
    n, m = len(want), len(got); L = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1):
            L[i][j] = max(L[i + 1][j], L[i][j + 1], L[i + 1][j + 1] + 1 if want[i] in got[j] else 0)
    out, i, j = {}, 0, 0
    while i < n and j < m:
        if want[i] in got[j] and L[i][j] == L[i + 1][j + 1] + 1: out[i] = j; i += 1; j += 1
        elif L[i + 1][j] >= L[i][j + 1]: i += 1
        else: j += 1
    return out


for page, ws in words.items():
    M = match(''.join(w['given by the signs'] for w in ws), helper[page]); i = 0
    for w in ws:
        at = [M.get(k) for k in range(i, i + len(w['signs'].split()))]; i += len(at)
        if w['class'] not in ('signs', 'A/G rule'): continue
        ok = None not in at and at[-1] - at[0] == len(at) - 1
        total += 1; good += ok; signs += len(at); same += sum(x is not None for x in at)
        if not ok: misses.append(f"{w['word']} ({w['date']})")
print(f'words given by the signs or the A/G rule: {total}; the copy alone spells {good}')
print(f'signs in them: {signs}; the same in the copy: {same}')
print('not spelled by the copy alone: ' + '; '.join(misses))
