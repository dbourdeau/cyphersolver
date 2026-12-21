import sys,os,pickle,random,math,numpy as np
S=sys.argv[1]; START=sys.argv[2]; OUT=sys.argv[3]; ROUNDS=int(sys.argv[4])
os.environ['LAM']='0.3'
TR=os.environ.get('TRANS','trans2.txt'); sys.argv=[sys.argv[0],S+'/'+TR,'it-cinquecento',S]
exec(open(S+'/hc.py',encoding='utf8').read().split("if __name__")[0])
lex=pickle.load(open(S+'/lex.pkl','rb')); TOT=sum(lex.values())
wl={w:math.log(c/TOT) for w,c in lex.items() if c>=3 and len(w)<=16}
# chunk boundaries (clear segments)
chunks=[];cur=[]
for w in words:
    if w is None:
        if cur: chunks.append(cur); cur=[]
    else: cur.append(w)
if cur: chunks.append(cur)
clen=[sum(len(w) for w in c) for c in chunks]
off=np.cumsum([0]+clen)
def seg(s):
    n=len(s); best=[0.0]+[-1e9]*n
    for i in range(1,n+1):
        b=-1e9
        for j in range(max(0,i-16),i):
            w=s[j:i]; v=wl.get(w)
            if v is None: v=-9-2.5*len(w)
            t=best[j]+v
            if t>b: b=t
        best[i]=b
    return best[n]
def sc(mp):
    x=mp[cx]; pl=''.join(letters[k] for k in x)
    s=sum(seg(pl[off[i]:off[i+1]]) for i in range(len(chunks)))
    run=int(((x[:-2]==x[1:-1])&(x[1:-1]==x[2:])).sum())
    cnt=np.bincount(x,minlength=NL)
    return s+0.4*m.score_idx(x)-0.3*np.abs(cnt-EXP).sum()-25*run
_s,_bm,_b=pickle.load(open(START,'rb'))
_old={s:letters[_bm[i]] for i,s in enumerate(_s)}
SPL={'W':'w'}
bm=np.array([letters.index(_old.get(s,_old.get(SPL.get(s,''),'e'))) for s in signs])
FIX=dict(x.split('=') for x in os.environ.get('FIX','').split(',') if x)
for k,v in FIX.items(): bm[signs.index(k)]=letters.index(v)
fixed={signs.index(k) for k in FIX}
rr=random.Random(int(os.environ.get('SEED','5')))
def climb2(mp,maxsweeps=10):
    cur=sc(mp)
    for sw in range(maxsweeps):
        imp=False
        order=[(s,l) for s in range(len(signs)) for l in range(NL) if s not in fixed]; rr.shuffle(order)
        for s,l in order:
            if mp[s]==l: continue
            old=mp[s]; mp[s]=l; v=sc(mp)
            if v>cur+1e-9: cur=v; imp=True
            else: mp[s]=old
        pairs=[(a,b) for a in range(len(signs)) for b in range(a+1,len(signs)) if mp[a]!=mp[b] and a not in fixed and b not in fixed]; rr.shuffle(pairs)
        for a,b in pairs:
            mp[a],mp[b]=mp[b],mp[a]; v=sc(mp)
            if v>cur+1e-9: cur=v; imp=True
            else: mp[a],mp[b]=mp[b],mp[a]
        if not imp: break
    return cur
best=climb2(bm); print('start',round(best,1),flush=True)
for rnd in range(ROUNDS):
    mp2=bm.copy()
    for _ in range(rr.randrange(1,3)): mp2[rr.choice([i for i in range(len(signs)) if i not in fixed])]=rr.randrange(NL)
    v=climb2(mp2,4)
    if v>best+1e-9: best,bm=v,mp2.copy(); print(rnd,round(best,1),flush=True)
pickle.dump((signs,bm,best),open(OUT,'wb'))
print(' '.join(f'{s}={letters[bm[i]]}' for i,s in enumerate(signs)))
pl=''.join(letters[i] for i in bm[cx]); pos=0; out=[]
for w in words:
    if w is None: out.append('|'); continue
    out.append(pl[pos:pos+len(w)]); pos+=len(w)
print(' '.join(out))
