#!/usr/bin/env python3
"""Calibration de la metrique W sur Dorffler 19/100-103 (transcription de M. German), hors lettre de 1699.
usage: calib.py LEX [NCHUNK] [LEN]"""
import json, os, random, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wmetric import load_table, load_lex, measure

CS = '/Users/bdudout/Documents/Veille cyber/_shared/cyphersolver'
T = '/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/dorffler-1686/c06/TABLE-C06.json'
lex = load_lex(sys.argv[1]); nch = int(sys.argv[2]) if len(sys.argv) > 2 else 30
L = int(sys.argv[3]) if len(sys.argv) > 3 else 26
table = load_table(T)
seq = []
for l in open(f'{CS}/research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl', encoding='utf-8'):
    d = json.loads(l)
    if d['tag'] != 'L':
        continue
    toks = re.findall(r'\d+', d['text'])
    if len(toks) >= 6 and not re.search(r'[A-Za-z]', d['text']):
        seq.extend(toks)
rng = random.Random(7)
res = []
for _ in range(nch):
    i = rng.randrange(0, len(seq) - L)
    s, c = measure(seq[i:i + L], table, lex, n=50, seed=rng.randrange(10**9))
    res.append((s, max(c)))
ok = sum(1 for s, m in res if s >= 0.85 and s >= m + 0.30)
print('seq', len(seq), 'S mean', round(sum(r[0] for r in res) / nch, 3), 'S min', round(min(r[0] for r in res), 3),
      'ctrlmax mean', round(sum(r[1] for r in res) / nch, 3), 'ctrlmax max', round(max(r[1] for r in res), 3),
      'PASS', ok, '/', nch)
