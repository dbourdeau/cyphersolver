"""Do the words give the digits, letter by letter? And how well do other stretches of Arabic do?
   python -X utf8 check.py [folder with plain Arabic texts, *.txt]   -> prints; check.log holds the run of 24 Dec 2026"""
import sys, re, glob, math
K = {}
for l in open('key.tsv', encoding='utf8'):
    if l[0] != '#': d, v = l.rstrip('\n').split('\t'); K.update({c: d for c in v.split()})
K.update({'ى': '1', 'ی': '1', 'ک': '2', 'ة': '5', 'أ': '1', 'إ': '1', 'آ': '1', 'ؤ': '6', 'ئ': '1'})
W = {'formula': 'وعلى النبيل|نفس الله', 'signature': 'رضوان على|صبح ازل'}
S = {l.split()[0]: ''.join(g[::-1] for g in l.split()[1:]) for l in open('transcription.txt', encoding='utf8') if l[0] != '#' and l.strip()}
for k, w in W.items():
    x = ''.join(K[c] for c in w if c in K); n = 1
    for d in S[k]: n *= 4 if d == '1' else 3
    print(f'{k}: page {S[k]}  words {x}  {sum(a == b for a, b in zip(S[k], x))} of {len(S[k])} digits; letter strings the digits allow: {n:,}')
if len(sys.argv) > 1:
    import numpy as np
    t = ''.join(re.sub(r'[^\u0621-\u064a]', '', open(f, encoding='utf8').read()) for f in sorted(glob.glob(sys.argv[1] + '/*.txt')))
    a = np.array([int(K[c]) for c in t if c in K], dtype=np.int8)
    for k, s in S.items():
        m = sum((a[i:len(a) - len(s) + 1 + i] == int(d)).astype(np.int8) for i, d in enumerate(s)); print(f'{k}: {len(m):,} stretches of {len(s)} letters in other texts; best agreement {m.max()} of {len(s)}, mean {m.mean():.1f}')
