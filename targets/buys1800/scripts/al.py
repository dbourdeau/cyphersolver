import re,sys,math,unicodedata,random
from collections import Counter,defaultdict
I='/files/input/' if False else __import__('os').environ.get('INPUT_DIR','.')+'/'
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if 'a'<=c<='z')
    return s.replace('j','i').replace('v','u').replace('y','i')
def groups(path):
    G=[]
    for l in open(path,encoding='utf-8'):
        if not l.strip() or l.startswith('#'): continue
        l=l.split('#')[0]; line=''
        for t in l.split():
            if re.fullmatch(r'L\d+',t): line=t; continue
            if t=='=' and G: G[-1]['eq']=1; continue
            d=t.endswith('?') or '[' in t
            t=re.sub(r'\[.*?\]','',t).rstrip('?')
            if re.match(r'\d',t): G.append(dict(c=t,line=line,doubt=d,eq=0))
    return G
def words(path):
    txt=''.join(l for l in open(path,encoding='utf-8') if not l.startswith('#'))
    txt=re.sub(r'=\s*\n','',txt); txt=txt.replace('Mt.','').replace('1e.','eersten')
    txt=re.sub(r'[\[\]?]','',txt)
    raw=[''.join(c for c in unicodedata.normalize('NFD',x.lower()) if 'a'<=c<='z') for x in re.split(r'[\s\-]+',txt)]
    return [w for w in raw if w]
PRE=('ge','be','uer','ver','ont','on','aan','uit','ouer','over','onder','af','op','in','om','toe','mede','her','wan','mis','uoor','voor','door','tegen','te','daar','hier','waar','zo','al')
def sylb(w):
    V='aeiouy'; b=set(); nuc=[]; i=0; n=len(w)
    while i<n:
        if w[i] in V or (w[i]=='j' and i>0 and w[i-1]=='i'):
            j=i
            while j<n and (w[j] in V or (w[j]=='j' and w[j-1]=='i')): j+=1
            nuc.append((i,j)); i=j
        else: i+=1
    for (a,e),(a2,e2) in zip(nuc,nuc[1:]):
        k=a2-e
        if k==1: b.add(e)
        elif k>=2: b.add(e+1); b.add(a2-1)
    for p in PRE:
        if w.startswith(p) and len(w)-len(p)>=3: b.add(len(p))
    for suf in ('en','de','te','den','ten','er','e','s','lijk','heid','ing','tie','de','d','t'):
        if w.endswith(suf) and len(w)-len(suf)>=2: b.add(len(w)-len(suf))
    return b
VOW=set('aeiou')
SYL=int(__import__('os').environ.get('SYL','1'))
class Unit:
    def __init__(s,name,G,W):
        s.name=name; s.G=G; s.raw=W; s.bd=set(); p=0
        for w in W: s.bd|={p+x for x in sylb(w)}; p+=len(w)
        W=[norm(w) for w in W]; s.W=W; s.C=''.join(W); s.ws=[]; s.we=[]; p=0; s.starts=[]
        for w in W:
            s.starts.append(p)
            for _ in w: s.ws.append(p); s.we.append(p+len(w))
            p+=len(w)
        s.assign=[None]*len(G)
TR=int(__import__('os').environ.get('TR','1'))
PRED={'-':0,'°':1,"'":2}
def p0(seg,bt,m,pc=None):
    if seg=='': return 0.0005
    if TR and pc is not None and len(seg)>=2 and m.get(seg,0)<3:
        k=0 if seg[0]<='g' else (1 if seg[0]<='p' else 2)
        return p0(seg,bt,m)*(2.5 if k==pc else 0.4)
    b=(0.05,0.015,0.004)[bt]
    if len(seg)==1: b*=0.2
    elif not (VOW&set(seg)): b*=0.2
    return b*(1+m.get(seg,0))**0.5
def viterbi(u,n,N,m,prior,band=170,skip=-9.0,noise=0.0,rnd=random):
    G=u.G; C=u.C; L=len(C); nG=len(G); NEG=-1e18
    best=[dict() for _ in range(nG+1)]; back=[dict() for _ in range(nG+1)]
    best[0][0]=0.0; ratio=L/nG
    for i in range(nG+1):
        bi=best[i]
        for j in sorted(bi):
            sc=bi[j]
            # skip a word (no group)
            if j<L and u.ws[j]==j:
                e=u.we[j]
                if sc+skip>bi.get(e,NEG):
                    bi[e]=sc+skip; back[i][e]=(i,j,None)
                    # ensure processed: sorted list fixed -> handle by recursion below
            if i==nG: continue
        # second pass to propagate skips properly
        js=sorted(bi)
        for j in js:
            if j<L and u.ws[j]==j:
                e=u.we[j]
                if bi[j]+skip>bi.get(e,NEG): bi[e]=bi[j]+skip; back[i][e]=(i,j,None)
        if i==nG: break
        c=G[i]['c']; nc=n.get(c,{}); Nc=N.get(c,0); pr=prior.get(c,{}); a=u.assign[i]
        ctr=(i+1)*ratio; bd=u.bd; pc=PRED.get(c[-1]); nb=best[i+1]; bk=back[i+1]; cache={}
        for j,sc in bi.items():
            if j<L: ws=u.ws[j]; we=u.we[j]
            else: ws=we=j
            for k in range(0,we-j+1):
                jj=j+k
                if abs(jj-ctr)>band: continue
                if SYL and jj!=we and jj not in bd: continue
                seg=C[j:jj]
                bt=0 if (k and j==ws and jj==we) else (1 if (j==ws or jj==we) else 2)
                key=(seg,bt); v=cache.get(key)
                if v is None:
                    cnt=nc.get(seg,0)-(1 if a==seg else 0)
                    tot=Nc-(1 if a is not None else 0)
                    v=math.log(cnt+pr.get(seg,0)+p0(seg,bt,m,pc))-math.log(tot+sum(pr.values())+1)
                    cache[key]=v
                if noise: v=v-noise*math.log(-math.log(rnd.random()+1e-12)+1e-12)
                if sc+v>nb.get(jj,NEG): nb[jj]=sc+v; bk[jj]=(i,j,seg)
    # backtrack
    i,j=nG,L; out=[None]*nG; pos=[None]*nG
    if L not in best[nG]: raise SystemExit('no path '+u.name)
    while (i,j)!=(0,0):
        pi,pj,seg=back[i][j]
        if seg is not None: out[pi]=seg; pos[pi]=pj
        i,j=pi,pj
    return out,pos,best[nG][L]
def train(units,prior,iters=6,verbose=False,noise0=0.0,seed=0):
    rnd=random.Random(seed)
    for u in units: u.assign=[None]*len(u.G)
    for it in range(iters):
        n=defaultdict(Counter); 
        for u in units:
            for g,a in zip(u.G,u.assign):
                if a is not None: n[g['c']][a]+=1
        N={c:sum(v.values()) for c,v in n.items()}
        m=Counter()
        for c,v in n.items():
            s,k=v.most_common(1)[0]
            if s: m[s]+=1
        for c,v in prior.items():
            for s in v:
                if c not in n: m[s]+=1
        ch=0; tot=0
        w=1.0 if it<2 else 0.3
        pr={c:{s:x*w for s,x in v.items()} for c,v in prior.items()}
        for u in units:
            out,pos,sc=viterbi(u,n,N,m,pr,noise=noise0*max(0,1-it/(iters-4)) if noise0 else 0.0,rnd=rnd); ch+=sum(a!=b for a,b in zip(out,u.assign)); u.assign=out; u.pos=pos; tot+=sc
        if verbose: print('iter',it,'changes',ch,'score %.1f'%tot,file=sys.stderr)
    return units
def mktable(units):
    n=defaultdict(Counter); att=defaultdict(Counter); ctx=defaultdict(list)
    for u in units:
        for i,(g,a) in enumerate(zip(u.G,u.assign)):
            n[g['c']][a]+=1; att[g['c']][u.name]+=1
            p=u.pos[i]; w=u.C[u.ws[p]:u.we[p]] if p<len(u.C) else ''
            ctx[g['c']].append((u.name,g['line'],a,w,g['doubt']))
    return n,att,ctx
def loadv1():
    P={}
    for l in open(I+'TABLE-BUYS-v1.tsv',encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if p[0]=='code' or not p[1]: continue
        P[p[0]]={norm(p[1]):{'sûr':3,'probable':1.5,'douteux':0.3}[p[2]]}
    return P
def load():
    A=Unit('A',groups(I+'CHIFFRE-A.txt'),words(I+'CLAIR-A.txt'))
    B=Unit('B',groups(I+'CHIFFRE-B.txt'),words(I+'CLAIR-B-complet.txt'))
    return A,B
if __name__=='__main__':
    import pickle
    A,B=load(); print(len(A.G),len(A.W),len(A.C),len(B.G),len(B.W),len(B.C))
    train([A,B],loadv1(),verbose=True)
    pickle.dump((A,B),open('AB.pkl','wb'))
