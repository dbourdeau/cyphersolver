import random, math, sys, os, re
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frozen") + "/"
def load_key():
    k = {}
    for l in open(W+'key.tsv'):
        p = l.rstrip('\n').split('\t')
        if p[0] == 'plain' or p[1] == '-': continue
        k[p[1]] = p[0]
    return k
def load_runs(fn, col):
    out = []
    for l in open(W+fn):
        if l.startswith('#') or l.startswith('run\t') or l.startswith('passage\t'): continue
        p = l.rstrip('\n').split('\t')
        out.append((p[0], p[col].split()))
    return out
def dec(signs, key):
    return ''.join(' ' if s == '/' else key.get(s, '?') for s in signs)
def norm(t):
    t = t.lower().replace('ß','ss').replace('j','i').replace('v','u')
    for a,b in (('ü','u'),('ö','o'),('ä','a')): t = t.replace(a,b)
    return re.sub('[^a-z]','',t)
def lev(a,b):
    prev = list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]
        for j,cb in enumerate(b,1):
            cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(ca!=cb)))
        prev=cur
    return prev[-1]
def shuffled(key, rng):
    signs = list(key); vals=[key[s] for s in signs]; rng.shuffle(vals)
    return dict(zip(signs, vals))
key = load_key()
# ---- Mesure 1
apr = load_runs('transcription-avril-P.tsv', 1)
ref = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(W+'lecture-f3-P.txt')}
R = ''.join(norm(ref[p]) for p,_ in apr)
def acc(k):
    D = ''.join(norm(dec(s,k)) for _,s in apr)
    return 1 - lev(D,R)/len(R), D
a_real, Dreal = acc(key)
rng = random.Random(11646)
wit = [acc(shuffled(key,rng))[0] for _ in range(200)]
print('M1 accord caractères clé gelée = %.4f ; meilleur témoin = %.4f ; moyenne témoins = %.4f' % (a_real, max(wit), sum(wit)/len(wit)))
print('M1 critère (>=0.85 et >= best+0.30):', a_real >= 0.85 and a_real >= max(wit)+0.30)
# accord en mots
dw = [dec(s,key) for _,s in apr]; rw=[ref[p] for p,_ in apr]
tot=ok=0
for d,r in zip(dw,rw):
    dws=[norm(x) for x in d.split()]; rws=[norm(x) for x in r.split()]
    for x in dws:
        tot+=1; ok+= x in rws
print('M1 accord en mots (mots décodés présents dans la lecture f.3 du même passage): %d/%d = %.3f' % (ok,tot,ok/tot))
for (p,s),r in zip(apr,rw): print('  P%s dec: %s\n      ref: %s' % (p, dec(s,key), r))
# ---- Mesure 2
jul = load_runs('transcription-juillet.tsv', 4)
train = norm_sep = '#' + '#'.join(norm(w) for w in open(W+'lecture-f3-complete.txt').read().split()) + '#'
A = 'abcdefghiklmnopqrstuwxyz#'
from collections import Counter
big = Counter(zip(train, train[1:])); uni = Counter(train[:-1])
V = len(set(train)) + 1
def lp(a,b): return math.log((big[(a,b)]+1)/(uni[a]+V))
def score(k):
    tot=0; n=0
    for _,s in jul:
        t='#'+'#'.join(norm(w) for w in dec(s,k).split())+'#'
        for a,b in zip(t,t[1:]): tot+=lp(a,b); n+=1
    return tot/n
s_real = score(key)
rng = random.Random(1540)
ws = [score(shuffled(key,rng)) for _ in range(2000)]
mu = sum(ws)/len(ws); sd = (sum((x-mu)**2 for x in ws)/len(ws))**.5
print('M2 score clé gelée = %.4f ; max témoins = %.4f ; moyenne = %.4f ; z = %.1f' % (s_real, max(ws), mu, (s_real-mu)/sd))
print('M2 critère (score > max des 2000):', s_real > max(ws))
for r,s in jul: print('  %s: %s' % (r, dec(s,key)))
