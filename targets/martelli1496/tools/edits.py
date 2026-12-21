import sys,os,pickle,math,re
S=sys.argv[1]; os.environ['LAM']='0.3'
sys.argv=[sys.argv[0],S+'/trans2.txt','it-cinquecento',S]
exec(open(S+'/hc.py',encoding='utf8').read().split("if __name__")[0])
lex=pickle.load(open(S+'/lex.pkl','rb')); TOT=sum(lex.values())
wl={w:math.log(c/TOT) for w,c in lex.items() if c>=3 and len(w)<=16}
_,bm,_=pickle.load(open(S+'/best3.pkl','rb'))
mp=bm
def seg(s):
    n=len(s); best=[0.0]+[-1e9]*n
    for i in range(1,n+1):
        b=-1e9
        for j in range(max(0,i-16),i):
            v=wl.get(s[j:i]); 
            if v is None: v=-9-2.5*len(s[j:i])
            t=best[j]+v
            if t>b:b=t
        best[i]=b
    return best[n]
def csc(idx):  # idx = list of sign ids for a chunk
    x=np.array(idx); pl=''.join(letters[mp[k]] for k in idx)
    return seg(pl)+0.4*m.score_idx(mp[x])
# chunk structure with line/word info
chunks=[];cur=[];lineinfo=[]
L=[]
for ln in open(S+'/trans2.txt',encoding='utf8'):
    ln=ln.rstrip(); n=int(re.match(r'(\d+)\.',ln).group(1)); body=re.sub(r'^\d+\.\s*','',re.sub(r'\{[^}]*\}','',ln))
    for tok in re.split(r'(\[[^\]]*\])',body):
        if tok.startswith('['):
            if cur: chunks.append(cur); cur=[]
            continue
        for w in tok.split():
            w=re.sub(r"[?'…]",'',w)
            for c in w: cur.append((sidx[c],n,w))
if cur: chunks.append(cur)
res=[]
for ch in chunks:
    ids=[c[0] for c in ch]; base=csc(ids)
    for p in range(len(ids)):
        ctx=''.join(letters[mp[k]] for k in ids[max(0,p-6):p+7])
        for s2 in range(len(signs)):
            if s2==ids[p] or mp[s2]==mp[ids[p]]: continue
            new=ids[:p]+[s2]+ids[p+1:]; g=csc(new)-base
            if g>6: res.append((g,'sub',ch[p][1],signs[ids[p]],signs[s2],ctx))
        new=ids[:p]+ids[p+1:]; g=csc(new)-base
        if g>6: res.append((g,'del',ch[p][1],signs[ids[p]],'',ctx))
        for s2 in range(len(signs)):
            new=ids[:p+1]+[s2]+ids[p+1:]; g=csc(new)-base
            if g>6: res.append((g,'ins',ch[p][1],signs[ids[p]],signs[s2],ctx))
res.sort(key=lambda t:-t[0])
seen=set()
for g,k,n,a,b,ctx in res[:90]:
    print(f'{g:5.1f} L{n} {k} at {a} -> {b}  [{ctx}]')
