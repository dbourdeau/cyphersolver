"""Test every held columnar order (bank.py) on letter ciphertexts; control = 300 random orders per width."""
import sys,random,re,numpy as np,pickle,os
sys.path.insert(0,'C:/Users/dbour/cypher-hunt500b/targets/stomoniakov1921')
import verify_stomoniakov as M
from bank import bank
P='lm.npy'
if not os.path.exists(P):
    wiki=M.load_frozen_wikipedia(); s=M.translit_1921(wiki[int(len(wiki)*.6):],2026,True)
    _,pr=M.build_kn_probs(s,4); np.save(P,np.log(np.maximum(pr[4],1e-12)).ravel())
TB=np.load(P)
def score(s):
    x=np.frombuffer(s.encode('ascii'),np.uint8).astype(int)-97
    w=np.lib.stride_tricks.sliding_window_view(x,4); w=w[((w>=0)&(w<26)).all(1)]
    return TB[w@np.array([26**3,26**2,26,1])].mean()
def load(fn):
    out={}; cur=None
    for l in open(fn,encoding='utf8'):
        l=l.strip()
        if l.startswith('#'): cur=l[1:].split('|')[0].strip(); out[cur]=''
        elif cur and l: out[cur]+=re.sub('[^a-z?]','',l.lower())
    return out
if __name__=='__main__':
    msgs=load(sys.argv[1]); B=bank(); rng=random.Random(1)
    widths=sorted({len(o) for o in B.values()})
    for lab,ct in msgs.items():
        if sys.argv[2:] and lab not in sys.argv[2:]: continue
        null={}
        for w in widths:
            v=[]
            for _ in range(300):
                o=list(range(w)); rng.shuffle(o); v.append(score(M.dec_col(ct,o)))
            null[w]=(max(v),np.mean(v),np.std(v))
        res=sorted(((score(M.dec_col(ct,o))-null[len(o)][0],k,len(o),score(M.dec_col(ct,o))) for k,o in B.items()),reverse=True)
        print(f'{lab}: {len(ct)} letters; best held orders (score minus max of 300 random orders of that width):')
        for d,k,w,s in res[:4]: print(f'   {d:+.3f} {k} w{w} score {s:.3f} z={(s-null[w][1])/null[w][2]:.1f}')
