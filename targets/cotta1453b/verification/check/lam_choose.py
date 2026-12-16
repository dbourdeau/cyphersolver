"""Choose g (lam, A2.07) or a (lamf, A3.01) for each plain lambda the readers could not separate, by which value gives the
higher character-trigram score over the decoded neighbourhood (6 letters each side). usage: python3 lam_choose.py in.txt out.txt"""
import sys, re, os
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from score import load_model
lp = load_model(os.path.join(here, 'it_lexicon_top30000.tsv'))   # rebuilt by make_lexicon.py
K = {}
for ln in open(os.path.join(here, '..', '..', 'key_albertoni97_f48r.tsv')).read().splitlines()[1:]:
    f = ln.split('\t'); K.setdefault(f[1], f[2])
def val(t):
    v = K.get(t)
    if v is None or v.startswith('NAME:'): return '#'
    return '' if v == 'NULL' else v
def sc(s):
    tot = 0.0
    for i, ch in enumerate(s):
        if not 'a' <= ch <= 'z': continue
        a = s[i-2] if i >= 2 and 'a' <= s[i-2] <= 'z' else ''
        b = s[i-1] if i >= 1 and 'a' <= s[i-1] <= 'z' else ''
        tot += lp(a if b else '', b, ch)
    return tot
out = []; na = ng = 0
for ln in open(sys.argv[1]).read().splitlines():
    lab, body = ln.split(':', 1)
    parts = re.split(r'(<clear>.*?</clear>)', body); nb = []
    for p in parts:
        if p.startswith('<clear>'): nb.append(p); continue
        t = p.split()
        for i, x in enumerate(t):
            if x != 'lam': continue
            left = ''.join(val(y) for y in t[max(0, i-4):i])[-6:]
            right = ''.join(val(y) for y in t[i+1:i+5])[:6]
            if sc(left + 'a' + right) > sc(left + 'g' + right): t[i] = 'lamf'; na += 1
            else: ng += 1
        nb.append(' '.join(t))
    out.append(lab + ': ' + ' '.join(' '.join(nb).split()))
open(sys.argv[2], 'w').write('\n'.join(out) + '\n'); print(sys.argv[1], 'a', na, 'g', ng)
