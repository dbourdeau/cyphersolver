"""Structure of the Utah 1858 letter: alphabet runs, repeated-letter runs, residue statistics."""
import sys, random, collections, math
sys.path.insert(0, '.')
lines = [l.strip().split(None, 1)[1].replace(')', '').replace(' ', '') for l in open('targets/utah1858/transcription.txt', encoding='utf-8') if l[:1] == 'P']
A = 'abcdefghijklmnopqrstuvwxyz'
def classify(s, minrun=4):
    """mark letters inside non-decreasing alphabet runs (step 0..3) of length >= minrun"""
    tag = [0]*len(s); i = 0
    while i < len(s):
        j = i
        while j+1 < len(s) and 0 <= A.index(s[j+1]) - A.index(s[j]) <= 3: j += 1
        if j - i + 1 >= minrun:
            for k in range(i, j+1): tag[k] = 1
        i = j+1
    return tag
tot = run = 0; residue = []
for s in lines:
    t = classify(s); tot += len(s); run += sum(t)
    residue.append(''.join(c if not x else ' ' for c, x in zip(s, t)))
res = ''.join(r.replace(' ', '') for r in residue)
print('letters', tot, 'in ascending runs (>=4)', run, f'{run/tot:.0%}', 'residue', len(res))
def ic(t):
    c = collections.Counter(t); n = len(t); return sum(v*(v-1) for v in c.values())/(n*(n-1))
print('IC whole', round(ic(''.join(lines)), 4), 'IC residue', round(ic(res), 4), '(English .066, random .038)')
print('residue freq', ''.join(k for k, _ in collections.Counter(res).most_common()))
from lang import lm
m = lm.load(sys.argv[1] if len(sys.argv) > 1 else 'en')
def score(t): return m.per_char(t)
s0 = score(res); sh = []
for _ in range(200):
    l = list(res); random.shuffle(l); sh.append(score(''.join(l)))
mu = sum(sh)/len(sh); sd = (sum((x-mu)**2 for x in sh)/len(sh))**.5
print(f'residue n-gram score/letter {s0:.3f}; shuffled mean {mu:.3f} sd {sd:.3f}; z = {(s0-mu)/sd:.1f}')
for r in residue: print(' '.join(r.split()))
