#!/usr/bin/env python3
"""BNE Mss/2043, ff. 33r, 37r-38v, 40r, 41r. python3 decode.py = decryption.txt (the rule alone, no correction); --count = count.txt"""
import csv, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from rule import dec
T = open(os.path.join(H, 'transcription.txt'), encoding='utf-8').read().splitlines()
if '--count' not in sys.argv:
    out = []; cut = False
    for l in T:
        if l.startswith('# f'): out.append('# ' + l.split()[1]); continue
        if l.startswith('#'): continue
        h, r = l.split(' ', 1); o = []
        for t in re.findall(r'<[^>]*>|\S+', r):
            if t.startswith('<'): o.append(t); continue
            c = t.endswith('/'); t = t.rstrip('/')
            if cut: out[-1] = out[-1][:-1] + '\0' + t; cut = c; continue
            o.append('\0' + t + ('/' if c else '')); cut = c
        out.append(h + ' ' + ' '.join(o))
    for l in out: print(re.sub(r'\0([^\s\0/]+)(?:\0([^\s\0/]+))?', lambda m: dec(m[1] + (m[2] or '')) or '[..]', l))
else:
    R = list(csv.DictReader(open(os.path.join(H, 'words.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    print('# words read by the key alone: grade sure or probable. With the clear text: also the open words with the clear at the same place (copy = yes)')
    for d in dict.fromkeys(r['doc'] for r in R):
        w = [r for r in R if r['doc'] == d]; assert all((dec(r['cipher']) or '-') == r['key'] for r in w)
        k = [r for r in w if r['grade'] != 'open']; p = [r for r in w if r['grade'] == 'probable']; g = [r for r in w if r['grade'] != 'open' or r['copy'] == 'yes']
        print(f"{d}\tcipher words {len(w)}\tkey alone {len(k)} = {len(k)/len(w):.3f} ({len(p)} probable)\twith the clear {len(g)} = {len(g)/len(w):.3f}\topen by the key: " + ', '.join(r['cipher'] for r in w if r['grade'] == 'open'))
