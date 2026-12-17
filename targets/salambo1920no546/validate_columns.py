"""Use docs/_validate.py's annealer on whole columns, conditioning on block lengths.
The stock substitution test cannot permute positions. No reading file is an input.
"""
import hashlib
import random
import statistics
import sys

import numpy as np
import replay

sys.path.insert(0, str(replay.HERE.parents[1]/'docs'))
sys.path.insert(0, str(replay.HERE.parent/'stomoniakov1921'))
import _validate as v
from verify_stomoniakov import load_frozen_wikipedia, translit_1921, build_kn_probs


def model():
    text = load_frozen_wikipedia()
    a, p = build_kn_probs(translit_1921(text[:int(len(text)*.6)],1921,True),5)
    r = a.copy()
    np.random.default_rng(42).shuffle(r)
    h = hashlib.sha256()
    tables = [None]
    for n in range(1,6):
        lp = np.log(np.maximum(p[n],1e-12)).astype(np.float32).ravel()
        idx = r[:len(r)-n+1].astype(np.int64)
        for j in range(1,n):
            idx = idx*26 + r[j:len(idx)+j]
        t = (lp-float(lp[idx].mean())).astype('<f')
        h.update(t.tobytes())
        tables.append(t)
    assert h.hexdigest()=='6a7c3c118984355e48ec64aae52f876890e91bee64d8a63af2c54f9c5047a15f'
    return tables


def array(s):
    return np.frombuffer(s.encode(),dtype='u1').astype(np.int32)-97


def score(v):
    """Mean log likelihood ratio, backing off at every erasure."""
    v = np.atleast_2d(v)
    good = v>=0
    cur = np.maximum(v,0)
    x = np.where(good,ll[1][cur],0.)
    for j in range(2,6):
        cur = cur[:,:-1]*26 + np.maximum(v[:,j-1:],0)
        good = good[:,:-1] & (v[:,j-1:]>=0)
        x[:,j-1:] = np.where(good,ll[j][cur],x[:,j-1:])
    return x.sum(axis=1)/(v>=0).sum(axis=1)


def reserve(s):
    w = replay.W
    rows = array(s[replay.CUT:len(s)//w*w]).reshape(-1,w)
    rng = np.random.default_rng(replay.KEY['target'])
    orders = rng.random((10000,w)).argsort(axis=1)
    null = np.concatenate([score(rows.T[k].transpose(0,2,1).reshape(len(k),-1))
                           for k in np.array_split(orders,20)])
    x = score(rows.ravel())[0]
    print('Reserve, complete rows only: %.6f z %+.2f ge %d/10000' %
          (x,(x-null.mean())/null.std(),sum(null>=x-1e-7)))


class Columns:
    def per_char(self, blocks):
        grid = np.column_stack(blocks).ravel()
        return float(score(grid)[0]), int((grid>=0).sum())


def whole(s):
    """Reassign equal-length blocks. For refits shuffle observed letters only."""
    w, n = replay.W, len(s)
    seq = list(range(w))
    rng = random.Random(1)
    sc = Columns()
    nb = v.neighbours([s[i::w] for i in seq])
    def grid(stream):
        return [array(stream[i::w].ljust((n+w-1)//w,'?')) for i in seq]
    def perm():
        key = seq[:]
        for g in [seq[:n%w],seq[n%w:]]:
            for i,j in zip(g,rng.sample(g,len(g))):
                key[i]=j
        return key
    inv = grid(s)
    real, observed = sc.per_char(inv)
    null = [sc.per_char([inv[i] for i in perm()])[0] for _ in range(200)]
    def fit(cols,start):
        return v.anneal(sc,seq,cols,start,v.effort(w,False),rng,nb=nb)[0]
    refits=[]
    for _ in range(6):
        letters = list(s.replace('?',''))
        rng.shuffle(letters)
        cols = grid(''.join(letters.pop() if c!='?' else '?' for c in s))
        refits.append(max(fit(cols,seq),fit(cols,perm())))
    power = max(fit(inv,perm()) for _ in range(2))
    print('Observed',observed,'of',n,'score %.6f refits'%real, ' '.join('%.5f'%a for a in refits))
    for name, a in [('orders',null),('refits',refits)]:
        print(name,'max %.5f z %+.2f' % (max(a),(real-statistics.mean(a))/statistics.stdev(a)))
    print('Random starts on actual tape: %.5f'%power)


if __name__=='__main__':
    ll = model()
    for name in ('original.txt','transcription.txt'):
        print(name,flush=True)
        s = replay.decode(name)[0]
        reserve(s)
        whole(s)
