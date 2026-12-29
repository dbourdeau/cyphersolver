import sys,os,gzip,json,random
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from lib import *
SH={norm(w) for w in 'a y o e de en el la lo le se si no su un al es me te ya va da he ha ir'.split()}
lex={norm(w) for w,n in json.load(gzip.open(D+'/es.json.gz')).items() if int(n)>=5 and len(w)>=4 and w.isalpha()}|SH|{norm(w) for w in 'que por con los las del una sus mas sin muy fin rey dia dos son ser fue hay ver mal asi tan esa ese eso mio paz'.split()}
MX=max(map(len,lex))
def table(ext=False):
    t={}
    for l in open(D+'/key.tsv',encoding='utf8').read().splitlines()[1:]:
        s,v,n,st=l.split('\t')
        if v!='?': t[s]=v.replace('/qu','').replace('(a)','a').replace('(es)','').replace('S. Mag[esta]d','smagestad')
    if False:
        for l in open(D+'/key_ext_predicted.tsv',encoding='utf8').read().splitlines()[1:]:
            s,v=l.split('\t')[:2]; t.setdefault(s,v)
    return t
def M1(groups,t):
    """part des groupes presents dans la table et entierement couverts par des mots du lexique (segmentation maximale, trous = coupures)"""
    seq=[];own=[]
    for i,g in enumerate(groups):
        v=t.get(bare(g)); s='#' if v is None else (norm(v) or '')
        for c in s: seq.append(c); own.append(i)
    s=''.join(seq); n=len(s)
    # DP : maximise lettres couvertes - 0.1 par mot (penalise les mots courts)
    best=[0.0]*(n+1); back=[None]*(n+1)
    for i in range(1,n+1):
        best[i]=best[i-1]; back[i]=None
        for L in range(1,min(MX,i)+1):
            w=s[i-L:i]
            if w in lex:
                b=best[i-L]+L-(0.9 if L<=2 else 0.3)
                if b>best[i]: best[i]=b; back[i]=L
    cov=[False]*n; words=[]; i=n
    while i>0:
        if back[i]:
            for k in range(i-back[i],i): cov[k]=True
            words.append(s[i-back[i]:i]); i-=back[i]
        else: words.append('['+s[i-1]+']'); i-=1
    ok=0
    for gi in range(len(groups)):
        idx=[k for k in range(n) if own[k]==gi]
        if idx and s[idx[0]]!='#' and all(cov[k] for k in idx): ok+=1
    return ok/len(groups),' '.join(reversed(words))
def S(groups,t,ref):
    s=norm(''.join('#' if t.get(bare(g)) is None else t[bare(g)] for g in groups)); return lcs(s,ref)/max(len(s),len(ref))
def run(cf,mf=None,ext=False,n=200,seed=79547):
    g=[x for _,l in cipher(cf) for x in l]; t=table(ext); ref=norm(margin(mf)) if mf else None
    m,w=M1(g,t); r=random.Random(seed); ks=list(t); vs=[t[k] for k in ks]; c1=[];c2=[]
    for _ in range(n):
        v=vs[:]; r.shuffle(v); q=dict(zip(ks,v)); c1.append(M1(g,q)[0]); 
        if ref: c2.append(S(g,q,ref))
    cov=sum(bare(x) in t for x in g)/len(g); c1.sort()
    print(f"{os.path.basename(cf)} ext={ext} groupes={len(g)} couverture={cov:.3f} M1={m:.3f} temoins M1 median={c1[n//2]:.3f} max={c1[-1]:.3f} -> {'PASSE' if m>=.85 and m>=c1[-1]+.3 else 'ECHOUE'}")
    if ref:
        c2.sort(); s=S(g,t,ref); print(f"   M2 (LCS avec la marge)={s:.3f} temoins median={c2[n//2]:.3f} max={c2[-1]:.3f} -> {'PASSE' if s>=.85 and s>=c2[-1]+.3 else 'ECHOUE'}")
    print('   lecture machine :',w)
    print('   signes absents :',sorted({bare(x) for x in g if bare(x) not in t}))
if __name__=='__main__': run(sys.argv[1],sys.argv[2] if len(sys.argv)>2 and sys.argv[2]!='-' else None,'ext' in sys.argv[3:])
