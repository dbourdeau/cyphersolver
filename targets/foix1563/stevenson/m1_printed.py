#!/usr/bin/env python3
"""M1 of PROTOCOL.md: are the ciphered passages of R9241 printed in La Ferriere ii?
Usage: python3 -I m1_printed.py DECODE.txt laferriere_ii_djvu.txt"""
import re, sys, random, unicodedata, difflib

def norm(s):
    s = re.sub(r'\[[^\]]*\]', '', s).lower()
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    return re.sub('[^a-z]', '', s.replace('v', 'u').replace('j', 'i').replace('y', 'i'))

def hits(passage, target, w=30, th=0.65):
    wins = [passage[i:i+w] for i in range(0, max(1, len(passage)-w+1), 10)]
    grams = {}
    for i in range(len(target)-3):
        grams.setdefault(target[i:i+4], []).append(i)
    n = 0
    for win in wins:
        cand = {}
        for k in range(len(win)-3):
            for p in grams.get(win[k:k+4], ()):
                s = (p-k)//3*3
                cand[s] = cand.get(s, 0)+1
        best = 0
        for s, c in sorted(cand.items(), key=lambda x: -x[1])[:60]:
            for d in (0, 1, 2):
                t = target[max(0, s+d):max(0, s+d)+w]
                best = max(best, difflib.SequenceMatcher(None, win, t, autojunk=False).ratio())
        n += best >= th
    return n/len(wins)

passages = {m[1]: norm(m[2]) for m in re.finditer(r'^# passage (\w) literal: (.*)$', open(sys.argv[1], encoding='utf-8').read(), re.M)}
lines = open(sys.argv[2], encoding='utf-8').read().split('\n')
start = next(i for i, l in enumerate(lines) if 'depuis  cpie  le' in l)
end = next(i for i in range(start, len(lines)) if lines[i].startswith('C.VTEniXE'))
target = norm(' '.join(lines[start:end]))
rest = norm(' '.join(lines[:start-20] + lines[end+20:]))
print(f'printed letter: OCR lines {start+1}-{end+1}, {len(target)} letters')
rng = random.Random(1564)
ctrl = [rest[o:o+len(target)] for o in (rng.randrange(len(rest)-len(target)) for _ in range(20))]
pos = ''.join(rng.choice('abcdefghilmnopqrstu') if rng.random() < .15 else c for c in target)
print(f'positive control (15 % noise): {hits(pos, target):.2f}')
for p, s in passages.items():
    c = [hits(s, t) for t in ctrl]
    sc = hits(s, target)
    print(f'passage {p}: {len(s)} letters, printed letter {sc:.2f}; controls mean {sum(c)/len(c):.2f} max {max(c):.2f};'
          f' printed: {sc >= .5 and sc > max(c)}')
