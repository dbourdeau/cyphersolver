"""Shared-order screen (second reader, 22 Dec 2026). For each pair of letter messages, one columnar order (complete
columnar, cells as in test_texts.json, readout blocks of length q+1 for plain columns < L mod w) is hill-climbed for BOTH
texts at once, widths 17-33, on the bigram table of run2.py. loss = (single best A + single best B - joint best) / letters. Two
messages that share an order lose little when forced onto one order; unrelated pairs lose more. dip = median loss over widths - least loss: a shared order shows as a dip at its width. Positive controls: two Russian texts (from the run2 training
text, so the control is optimistic) transposed with one random order; negative: the same with two orders.
Usage: shared.py control | shared.py <shard> <nshards>"""
import sys,json,random,numpy as np,itertools,time
from numba import njit
SR='C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-22/wbh_b/order_test/second_reader'
sys.path.insert(0,SR); sys.path.insert(0,SR+'/..')
import run2 as R
M=R.M
@njit(cache=True)
def score1(s,L,w,o):
    q=L//w; r=L%w; n=len(s)
    st=np.zeros(w,np.int64); ln=np.zeros(w,np.int64); acc=0
    for i in range(w):
        c=o[i]; l=q+(1 if c<r else 0); st[c]=acc; ln[c]=l; acc+=l
    t=0.
    for c in range(w-1):
        for k in range(ln[c+1]):
            i=st[c]+k; j=st[c+1]+k
            if i<n and j<n: t+=M[s[i],s[j]]
    return t
@njit(cache=True)
def climb(s1,L1,s2,L2,w,iters,seed,both):
    np.random.seed(seed); o=np.random.permutation(w); 
    cur=score1(s1,L1,w,o)+(score1(s2,L2,w,o) if both else 0.); best=cur
    for k in range(iters):
        a=np.random.randint(w); b=np.random.randint(w)
        if a==b: continue
        no=o.copy()
        if np.random.random()<.5: no[a],no[b]=o[b],o[a]
        else:
            x=no[a]; 
            if a<b:
                for i in range(a,b): no[i]=no[i+1]
            else:
                for i in range(a,b,-1): no[i]=no[i-1]
            no[b]=x
        new=score1(s1,L1,w,no)+(score1(s2,L2,w,no) if both else 0.)
        T=3*(1-k/iters)+.05
        if new>=cur or np.random.random()<np.exp((new-cur)/T):
            o=no; cur=new
            if cur>best: best=cur
    return best
def arr(t): return np.array([ord(z)-97 if 'a'<=z<='z' else 26 for z in t],np.int64)
W=range(17,34); IT=20000; RS=3
def single(s,L,w): return max(climb(s,L,s,L,w,IT,sd,False) for sd in range(RS))
def joint(a,La,b,Lb,w): return max(climb(a,La,b,Lb,w,IT,sd,True) for sd in range(RS))
def enc(p,o):
    w=len(o); L=len(p); q,r=divmod(L,w)
    cols={c:p[c::w] for c in range(w)}
    return ''.join(cols[c] for c in o)
if __name__=='__main__':
    if sys.argv[1]=='control':
        txt=R.txt; rng=random.Random(7)
        for trial in range(10):
            w=rng.randint(19,30); o1=list(range(w)); rng.shuffle(o1); o2=o1[:]; rng.shuffle(o2)
            i=rng.randint(0,len(txt)-1500); p1=txt[i:i+rng.randint(200,700)]; j=rng.randint(0,len(txt)-1500); p2=txt[j:j+rng.randint(200,700)]
            for lab,(oa,ob) in (('same',(o1,o1)),('diff',(o1,o2))):
                a=arr(enc(p1,oa)); b=arr(enc(p2,ob))
                Rs=[]
                for ww in W:
                    sa=single(a,len(a),ww); sb=single(b,len(b),ww); sj=joint(a,len(a),b,len(b),ww); Rs.append((round((sa+sb-sj)/(len(a)+len(b)),4),ww))
                print('control',trial,lab,'true w',w,'L',len(p1),len(p2),'dip %.4f'%(sorted(r for r,_ in Rs)[len(Rs)//2]-min(Rs)[0]),'min loss',min(Rs),'at true w',[x for x in Rs if x[1]==w],flush=True)
        sys.exit()
    T=json.load(open(__file__.replace('shared.py','test_texts.json')))
    keys=[k for k in sorted(T) if k!='r21']
    S={k:(arr(T[k]['text']),max(T[k]['cells'])) for k in keys}
    sh,ns=int(sys.argv[1]),int(sys.argv[2])
    pairs=list(itertools.combinations(keys,2))
    sing={}
    for n,(x,y) in enumerate(pairs):
        if n%ns!=sh: continue
        out=[]
        for ww in W:
            for z in (x,y):
                if (z,ww) not in sing: sing[z,ww]=single(S[z][0],S[z][1],ww)
            sj=joint(S[x][0],S[x][1],S[y][0],S[y][1],ww); out.append((round((sing[x,ww]+sing[y,ww]-sj)/(len(S[x][0])+len(S[y][0])),4),ww))
        print(x,y,'dip %.4f'%(sorted(r for r,_ in out)[len(out)//2]-min(out)[0]),'minloss',min(out),'all',' '.join(f'{r}@{w}' for r,w in out),flush=True)
