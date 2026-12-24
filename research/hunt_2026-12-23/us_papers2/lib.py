import json,re,os,sys,math
sys.path.insert(0,'C:/Users/dbour/cypher-hunt500b')
from q import search
from locfetch import fetch
def alto_url(r):
    for u in r.get('image_url',[]):
        if 'word-coordinates-service' in u: return u
def words(r):
    """ordered list of (term, block, idx, coords)"""
    u=alto_url(r)
    b=fetch(u,'json') if u else None
    if not b: return []
    d=json.loads(b); out=[]
    for seg in d.values():
        for t,occ in (seg.get('coords') or {}).items():
            for o in occ: out.append((o['term'],o['position'][0],o['position'][1],o['coordinates']))
    out.sort(key=lambda w:(w[1],w[2])); return out
def rid(r): return r['id'].split('/resource/')[-1]
FREQ=None
def known():
    global FREQ
    if FREQ is None:
        from collections import Counter
        import glob
        FREQ=Counter()
        for f in glob.glob('C:/Users/dbour/cypher*/lang/corpora/en-*.txt'):
            FREQ.update(re.findall('[a-z]+',open(f,encoding='utf8',errors='ignore').read(12_000_000).lower()))
    return FREQ
def odd(t):
    """0 ordinary, 1 unlike English"""
    if t.isdigit(): return 0.5 if len(t)>=2 else 0
    if len(t)==1: return 0.5 if t not in 'ai' else 0
    return 0 if known()[t]>=3 else 1
VOW=set('aeiouy')
def runs(W,win=10,thr=0.8):
    """stretches of consecutive words nearly all non-English, with enough letters"""
    o=[odd(w[0]) for w in W]; res=[]; i=0
    while i+win<=len(W):
        if sum(o[i:i+win])/win>=thr:
            j=i+win
            while j<len(W) and sum(o[j-win+1:j+1])/win>=thr-0.1: j+=1
            res.append((i,j)); i=j
        else: i+=1
    return res
def text(W,a,b): return ' '.join(w[0] for w in W[max(0,a):b])
def full(r):
    u=alto_url(r)
    b=fetch(u+'&full_text=1','json') if u else None
    if not b: return ''
    d=json.loads(b)
    return '\n'.join((v.get('full_text') or '') if isinstance(v,dict) else str(v) for v in d.values()) if isinstance(d,dict) else str(d)
