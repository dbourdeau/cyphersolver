# Does the token mass per "page" follow a French alphabetical dictionary profile (cyclically shifted)?
from corp import *
import numpy as np, re, unicodedata, collections, random
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if unicodedata.category(c)!='Mn')
txt=open('gut_fr.txt',encoding='utf-8').read().lower()
txt=txt.replace('’',"'")
words=re.findall(r"[a-zàâäçéèêëîïôöùûüÿœ]+'?",txt)
fc=collections.Counter(strip(w).replace('œ','oe') for w in words)
def french_profile(N=6000,npages=100):
    top=[w for w,_ in fc.most_common(N)]
    top.sort()
    prof=np.zeros(npages)
    for i,w in enumerate(top): prof[int(i*npages/len(top))]+=fc[w]
    return prof/prof.sum()
def smooth(v,k=1):
    out=np.zeros_like(v,dtype=float)
    for d in range(-k,k+1): out+=np.roll(v,d)
    return out/(2*k+1)
def page_mass(c,conv):
    m=np.zeros(100)
    for g,n in c.items(): m[int(g[2:]) if conv=='last' else int(g[:2])]+=n
    return m/m.sum()
def test(c,label,N=6000,k=1):
    fp=smooth(np.log(french_profile(N)+1e-4),k)
    for conv in ('last','first'):
        pm=smooth(np.log(page_mass(c,conv)+1e-4),k)
        res=[]
        for rev in (1,-1):
            x=pm[::rev]
            cc=[np.corrcoef(np.roll(x,-s),fp)[0,1] for s in range(100)]
            res.append((max(cc),int(np.argmax(cc)),rev))
        # null: permute pages
        null=[]
        rng=np.random.default_rng(0)
        raw=np.log(page_mass(c,conv)+1e-4)
        for _ in range(300):
            x=smooth(rng.permutation(raw),k)
            null.append(max(np.corrcoef(np.roll(x,-s),fp)[0,1] for s in range(100)))
        null=np.array(null)
        print(label,conv,'best corr fwd %.3f (shift %d), rev %.3f (shift %d) | permuted-page null: mean %.3f, 95%% %.3f, max %.3f'%(res[0][0],res[0][1],res[1][0],res[1][1],null.mean(),np.quantile(null,.95),null.max()))
if __name__=='__main__':
    # sanity check on the 1904 telegram (70 groups only)
    import y1904_align as Y
    c04=collections.Counter(g for g in Y.G if '?' not in g)
    for k in (1,2):
        print('smoothing ±%d pages'%k)
        test(c04,'1904b',k=k)
        test(counter('H1'),'H1',k=k); test(counter('H2'),'H2',k=k)
