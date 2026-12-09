import re,sys,os,glob,math,collections,json
from array import array
D='/tmp/d'; sys.path.insert(0,D)
from outil import norm as n0
import mesure_v3 as M
GRX=re.compile(r'^(\d{1,3})([=\-~v:+."]?)(\??)$')
def groups(path):
    out=[]
    for line in open(path,encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        for t in line.split():
            m=GRX.match(t)
            if m: out.append(m.group(1)+m.group(2))
    return out
def clear(path):
    t=open(path,encoding='utf-8').read().split('\n#FIN-ENTETE\n')[-1]
    t=re.sub(r'-\s*\n\s*','',t)
    return [w for w in (n0(x) for x in re.findall(r"[\wÀ-ÿ']+",t)) if w]
def stem(w):
    w=w.replace('ch','g').replace('ph','f').replace('dt','t').replace('th','t')
    for suf in ('en','e','n'):
        if len(w)>3 and w.endswith(suf): return w[:-len(suf)]
    return w
LET=sorted(os.path.basename(f).split('-chiffre')[0] for f in glob.glob(D+'/*-chiffre.txt') if 'CIBLE' not in f)
class L: pass
def load(name):
    o=L(); o.name=name; o.G=groups(f'{D}/{name}-chiffre.txt'); o.W=clear(f'{D}/{name}-clair.txt')
    o.S=''.join(o.W); N=len(o.S); o.N=N; o.isb=[False]*(N+1); o.wend=[N]*(N+1); o.wst=[0]*(N+1); p=0
    for w in o.W:
        o.isb[p]=True
        for k in range(len(w)): o.wend[p+k]=p+len(w); o.wst[p+k]=p
        p+=len(w)
    o.isb[N]=True; o.wst[N]=N; o.path=None; o.prior={}
    return o
def seedkey(exclude=()):
    K=collections.defaultdict(lambda: collections.defaultdict(float))
    for f in glob.glob(D+'/*-align.tsv'):
        let=os.path.basename(f).split('-align')[0]
        if let in exclude: continue
        for line in open(f,encoding='utf-8'):
            p=line.rstrip('\n').split('\t')
            if len(p)<6 or p[0]=='pos': continue
            code,val,conf=p[3].strip(),p[4].strip(),p[5].strip().upper()
            if code.endswith('?') or not GRX.match(code): continue
            if val.lower()=='<nul>': v=''
            elif not val or val.startswith('<') or '?' in val: continue
            else: v=''.join(n0(x) for x in val.strip('-').split())
            if v=='' and val.lower()!='<nul>': continue
            K[code][v]+={'HIGH':1.5,'MED':0.5,'LOW':0.2}.get(conf,0)
    return K
NEG=-1e9
def prior(o,p):
    r=o.prior.get(p)
    if r is None:
        r=[(0,-2.5)]; S=o.S; N=o.N; nb=0; sb=0.4 if o.isb[p] else 0.0
        for Ln in range(1,13):
            q=p+Ln
            if q>N: break
            if Ln>1 and o.isb[q-1+0] and o.isb[q-1] and (q-1)>p: nb+=1
            if nb>1: break
            r.append((Ln,-0.3*abs(Ln-4)+sb+(0.4 if o.isb[q] else 0.0)-1.2*nb))
        o.prior[p]=r
    return r
def align(o,K,band0=0.2,band1=250,skipc=1.5):
    G=o.G; n=len(G); N=o.N; S=o.S; isb=o.isb; wend=o.wend
    if o.path is None:
        b=max(250,int(band0*N)); cen=[int(i*N/max(1,n)) for i in range(n+1)]
    else:
        b=band1; cen=o.path
    pth=o.path
    row=[NEG]*(N+1); row[0]=0.0; BP=[]; SK=[]
    for i in range(n+1):
        if pth is None: lo=max(0,cen[i]-b); hi=min(N,cen[i]+b)
        else: lo=max(0,min(pth[max(0,i-1)],pth[i])-b); hi=min(N,max(pth[i],pth[min(n,i+1)])+b)
        if i==n: hi=N
        sk=bytearray(N+1)
        # skips within row
        p=lo
        while p<N and p<=hi+ (N if i==n else 0):
            if isb[p] and row[p]>NEG:
                q=wend[p]; v=row[p]-skipc
                if v>row[q]: row[q]=v; sk[q]=1
            p+=1
        SK.append(sk)
        if i==n: break
        c=G[i]; cand=K.get(c); nxt=[NEG]*(N+1); bp=array('i',[-1])*(N+1)
        strong=[]; weak=[]; stems=set(); pen=0.0
        if cand:
            for v,w in cand.items():
                if w>=1.0:
                    strong.append(v)
                    if len(v)>3: stems.add(stem(v))
                else: weak.append(v)
            if strong: pen=-2.5
        for p in range(lo,hi+1):
            base=row[p]
            if base<=NEG: continue
            done=set()
            for v in strong:
                if S.startswith(v,p):
                    q=p+len(v); sc=base+(3+0.4*min(len(v),8) if v else 0.3)
                    done.add(q)
                    if sc>nxt[q]: nxt[q]=sc; bp[q]=p*2+1
                    # flexion
                    we=wend[q] if q<N else N
                    if v and q<N and not isb[q] and S[q:we] in ('e','n','en','s','t') and len(v)>3:
                        sc2=sc-0.6
                        if sc2>nxt[we]: nxt[we]=sc2; bp[we]=p*2+1
                        done.add(we)
            if stems and isb[p] and p<N:
                q=wend[p]
                if q not in done and stem(S[p:q]) in stems:
                    sc=base+3+0.4*min(q-p,8)-0.6
                    if sc>nxt[q]: nxt[q]=sc; bp[q]=p*2+1
                    done.add(q)
            wk={}
            for v in weak:
                if v and S.startswith(v,p): wk[len(v)]=0.8+0.2*len(v)+2*min(cand[v],1)
            for Ln,ps in prior(o,p):
                q=p+Ln
                if q in done: continue
                sc=base+ps+pen+wk.get(Ln,0.0)
                if sc>nxt[q]: nxt[q]=sc; bp[q]=p*2
        BP.append(bp); row=nxt
    # backtrace
    res=[None]*n; p=N; i=n; path=[0]*(n+1); skips=[False]*(n+1)
    while True:
        while SK[i][p]:
            p=o.wst[p-1]; skips[i]=True
        path[i]=p
        if i==0: break
        e=BP[i-1][p]; pp=e>>1; res[i-1]=(pp,p,e&1); p=pp; i-=1
    o.path=path; o.res=res; o.skips=skips; o.score=row[N]
    return row[N]
def occs(o):
    """yield (i,code,value_with_spaces,lb,rb,matched,pinned)"""
    n=len(o.G); out=[]
    for i,(p,q,m) in enumerate(o.res):
        s=''
        for k in range(p,q):
            if k>p and o.isb[k]: s+=' '
            s+=o.S[k]
        lok=(i==0) or (o.res[i-1][2] and not o.skips[i])
        rok=(i==n-1) or (o.res[i+1][2] and not o.skips[i+1])
        out.append((i,o.G[i],s,o.isb[p],o.isb[q],m,lok and rok))
    return out
