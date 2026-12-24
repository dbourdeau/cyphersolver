#!/usr/bin/env python3
"""python3 -I -B apply.py cle.tsv t117.txt corpus.txt  (rule fixed in PREREG.md)"""
import sys, random, math, re, unicodedata, collections
key = {int(a): b for a, b, _ in (l.split('\t') for l in open(sys.argv[1]).read().split('\n')[1:] if l)}
nums = [int(x) if x.isdigit() else None for x in open(sys.argv[2]).read().split()]
dec = ''.join(key.get(n, '·') for n in nums)
cov = sum(n in key for n in nums)
print('decode:', dec); print('covered: %d/%d = %.1f%%' % (cov, len(nums), 100*cov/len(nums)))
t = unicodedata.normalize('NFD', open(sys.argv[3], encoding='utf-8', errors='ignore').read().lower())
t = re.sub('[^a-z]', '', t).replace('j', 'i').replace('v', 'u')
bi = collections.Counter(a+b for a, b in zip(t, t[1:])); uni = collections.Counter(t[:-1])
def score(k):
    s = [k.get(n) for n in nums]
    p = [(a, b) for a, b in zip(s, s[1:]) if a and b]
    return (sum(math.log((bi[(a+b).replace('j','i').replace('v','u')]+1)/(uni[a.replace('j','i').replace('v','u')]+26)) for a, b in p)/len(p) if p else None), len(p)
real, npairs = score(key)
print('pairs:', npairs)
if cov < 30: print('control: not possible (fewer than 30 covered numbers)'); sys.exit()
rng = random.Random(1759); codes = sorted(key); vals = [key[c] for c in codes]; n = 5000; ge = 0; sh = []
for _ in range(n):
    v = vals[:]; rng.shuffle(v); s, _p = score(dict(zip(codes, v))); sh.append(s); ge += s >= real
sh.sort(); print('real %.4f  99th %.4f  max %.4f  shuffles>=real %d/%d' % (real, sh[int(.99*n)], sh[-1], ge, n))
