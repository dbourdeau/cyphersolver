import json,re,glob,random,math,sys
import numpy as np
sys.path.insert(0,'.')
from lit import T
B='C:/Users/dbour/cypher-hunt500b/targets/'
O={}
for k,v in json.load(open(B+'rossia1920/keys.json',encoding='utf8')).items():
    if isinstance(v,dict) and 'readout_order_zero_based' in v:
        o=tuple(v['readout_order_zero_based'])
        if o not in O.values(): O[k]=o
for t in ('chicherin1920no53','chicherin1919caw6241','chicherin1919no1499','chicherin1919no1576','chicherin1919no1586'):
    O[t]=tuple(json.load(open(B+t+'/key.json',encoding='utf8'))['order'])
k=json.load(open(B+'chicherin1920no278/key.json')); O['no278']=tuple(k['received_block_order_zero_based'])
w=json.load(open(B+'moscow1920no356/key.json'))['wire_block_for_each_plain_column_zero_based']; O['no356']=tuple(int(i) for i in np.argsort(w))
# bigram+trigram model from ROSSIA reading words
txt=''
for f in glob.glob(B+'rossia1920/*/alignment.tsv'):
    for l in open(f,encoding='utf8').read().splitlines()[1:]:
        c=l.split('\t'); 
        if len(c)>2: txt+=re.sub('[^a-z]','',c[2])
print(len(txt),len(O))
A=np.full((27,27),.3); 
for a,b in zip(txt,txt[1:]): A[ord(a)-97,ord(b)-97]+=1
u=A[:26,:26].sum(0)/A[:26,:26].sum()
M=np.zeros((27,27)); M[:26,:26]=np.log(A[:26,:26]/A[:26,:26].sum(1,keepdims=True)/u)
def score(s,L,o,rng,it=1500):
    w=len(o);q,r=divmod(L,w);ln=[q+(c<r) for c in o]
    pos={c:i for i,c in enumerate(o)}
    n=len(s); base=np.cumsum([0]+ln[:-1])
    pad=np.concatenate([np.full(60,26),s,np.full(400,26)])
    H=q+1; pairs=[(pos[c],pos[c+1],0) for c in range(w-1)]+[(pos[w-1],pos[0],1)]
    def col(i,d): 
        z=pad[60+base[i]+d:60+base[i]+d+ln[i]]
        return np.concatenate([z,np.full(H-len(z),26)])
    def ps(p,cs):
        a,b,sh=p; x,y=cs[a],cs[b]
        return M[x[:H-1],y[1:]].sum() if sh else M[x,y].sum()
    # drift: monotone-ish offsets; block moves
    d=np.zeros(w,int); cs=[col(i,0) for i in range(w)]
    cur=sum(ps(p,cs) for p in pairs); best=cur
    for k in range(it):
        i=rng.randrange(w); step=rng.choice([-5,-2,-1,1,2,5]); nd=d.copy()
        if rng.random()<.5: nd[i:]+=step
        else: nd[i]+=step
        if abs(nd).max()>45: continue
        if np.abs(np.diff(nd)).max()>10: continue
        nc=[col(j,nd[j]) if nd[j]!=d[j] else cs[j] for j in range(w)]
        pen=0.8*(np.count_nonzero(np.diff(nd)))-0.8*np.count_nonzero(np.diff(d))
        new=sum(ps(p,nc) for p in pairs)
        Tm=3*(1-k/it)+.2
        if new-cur-pen>0 or rng.random()<math.exp((new-cur-pen)/Tm): d,cs,cur=nd,nc,new; best=max(best,cur)
    return best
if __name__=='__main__':
    rng=random.Random(1)
    for (n,L),t in T.items():
        s=np.array([ord(c)-97 if c.isalpha() else 26 for c in re.sub(r'\s','',t)])
        res=sorted(((round(max(score(s,L,o,rng) for _ in range(2)),1),k,len(o)) for k,o in O.items()),reverse=True)
        nul=[]
        for _ in range(16):
            o=list(rng.choice(list(O.values()))); rng.shuffle(o); nul.append(max(score(s,L,o,rng) for _ in range(2)))
        print(n,L,len(s),res[:4],'null max',round(max(nul),1),'mean',round(sum(nul)/len(nul),1),flush=True)
