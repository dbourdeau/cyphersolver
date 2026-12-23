import re,sys,collections
import os; W=os.path.dirname(os.path.abspath(__file__))+'/'  # path made relative after the freeze
def norm(s):
    s=s.lower().replace('v.e.','ue').replace('v','u').replace('j','i').replace('y','i').replace('ç','z')
    for a,b in zip('áéíóúñ','aeioun'): s=s.replace(a,b)
    s=re.sub(r'[^a-z]','',s); return re.sub(r'(.)\1+',r'\1',s)
def toks(doc,f='readerB'):
    out=[];on=False
    for l in open(W+f'{f}.txt'):
        l=l.rstrip()
        m=re.match(r'=+ (D\d+)_(\d)',l)
        if m: on=m.group(1)==doc; pg=m.group(2); ln=0; continue
        if not on or not l or l[0]=='#': continue
        ln+=1
        l=re.sub(r'\{[^}]*\}',' ',l)
        for t in l.replace('[',' ').replace(']',' ').split():
            u=t.rstrip('?')
            out.append((u,f'p{pg}L{ln}',t.endswith('?')))
    return out
def clear(doc,cut=None):
    t=''.join(l for l in open(W+f'clear_{doc}.txt') if l[0]!='#')
    t=re.sub(r'\{[^}]*\}',' ',t); t=t.replace('/\n','').replace('/','').replace('\n',' ')
    if cut: t=t[:t.index(cut)]
    return t
def loadkey():
    m={}
    for l in open(W+'K0_ronquillo1645_c2583d09dda9.tsv').read().splitlines()[1:]:
        s,v=l.split('\t')[:2]
        s=s.replace('‡','+').replace('θ','O-').replace('ƒ','F').replace('□','SQUARE').replace('3̲','J_')
        if v=='V.E.': v='ue'
        if s not in m: m[s]=norm(v)
    m['X-']=''; return m
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[j-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def align(T,C,key,maxl=14,band=250):
    n,m=len(T),len(C); INF=1e9; prev={0:0}; back=[]
    cache={}
    for i,(t,_,_) in enumerate(T):
        cur={};bk={}
        code=re.match(r'\d{3}',t) or not re.match(r'^(\d\d?|[A-Za-z]|[a-z]{2})[+=÷_^]*$',t)
        known=t in key
        for j,c in prev.items():
            for L in range(0,(max(len(key[t])+3,3) if known else (maxl if code else 4))+1):
                if j+L>m: break
                s=C[j:j+L]
                if known:
                    k=(t,s);
                    if k not in cache: cache[k]=ed(key[t],s)
                    w=cache[k]
                else: w=.9+ (0.05*L if L else .3) + (0.15*abs(L-1.5) if not code else 0)
                v=c+w
                if v<cur.get(j+L,INF): cur[j+L]=v; bk[j+L]=j
        if len(cur)>600:
            b=min(cur.values()); cur={j:v for j,v in cur.items() if v<b+45}
        back.append(bk); prev=cur
    j=m if m in prev else max(prev); cost=prev[j]; out=[]
    for i in range(n-1,-1,-1):
        k=back[i][j]; out.append((T[i],C[k:j])); j=k
    return cost,out[::-1]
