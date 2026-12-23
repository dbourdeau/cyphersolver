"""python3 learn.py : aligns nos. 13, 14, 11 and V1-V3 with their clear leaves; for every sign prints what the clear leaf has at its place.
A place counts as CLEAN when both neighbours have a grade C value (or a value already closed here) in place."""
import re,sys,collections
from score import norm,load_key,alias
def ckey(f):
    k={};g={}
    for l in open(f,encoding='utf8'):
        if l.startswith('#') or l.startswith('group'): continue
        p=l.rstrip('\n').split('\t')
        if len(p)<2: continue
        k[p[0]]=norm(p[1]) if 'nula' not in p[1] else ''; g[p[0]]=p[2] if len(p)>2 else 'C'
    return k,g
def cipher(f):
    g=[]
    for l in open(f,encoding='utf8'):
        if l[0]=='#': continue
        p=re.sub('<[^>]*>','<>',l).split()
        g+=[(p[0],'<>' if t in('/','...') or '<>' in t else t) for t in p[1:] if t not in('.',',')]
    return g
def clear(f): return norm(''.join(re.sub(r'\[\.\.\.\]|\{\?\}','',l) for l in open(f,encoding='utf8') if l[0]!='#'))
def align(gs,pt,tab,band=1500):
    INF=-1e9;n=len(pt);N=len(gs);S={0:0.0};bk=[]
    for q,(_,g) in enumerate(gs):
        v=tab.get(alias.get(g,g));T={};b={};mid=(q+1)*n/N
        if g=='<>':                        # slash, fold, words in clear: the clear leaf may run on (or be cut) here
            best=INF;bi=None
            for i in sorted(S):
                if S[i]>best: best=S[i];bi=i
            for j in range(0,n+1):
                if j in S: T[j]=S[j];b[j]=(j,None)
            run=INF;ri=None
            for j in range(0,n+1):
                if j in S and S[j]-.6>run: run=S[j]-.6;ri=j
                if ri is not None and j>ri and run>T.get(j,INF): T[j]=run;b[j]=(ri,None)
                run-=.004
            S={j:v for j,v in T.items() if v>max(T.values())-14};bk.append(b);continue
        null=g[-1] in '~_' and v is None
        def put(j,s,i,ok):
            if j<=n and abs(j-mid)<band and s>T.get(j,INF): T[j]=s;b[j]=(i,ok)
        for i,s in S.items():
            if v is not None and v!='':
                if pt.startswith(v,i): put(i+len(v),s+min(1+.15*(len(v)-1),2),i,True)
                elif i and v[0]==pt[i-1] and pt.startswith(v[1:],i): put(i+len(v)-1,s+.9,i,True)
                for L in range(0,5): put(i+L,s-.03*L-.25,i,False)
            elif null or v=='':
                put(i,s,i,None)
                for L in range(1,8): put(i+L,s-.3-.02*L,i,None)
            else:
                for L in range(0,16): put(i+L,s-.012*L-(.05 if L==0 else 0),i,None)
        m=max(T.values());S={j:v for j,v in T.items() if v>m-14};bk.append(b)
    j=max(S,key=lambda j:S[j]-.02*(n-j));out=[]
    for g,b in zip(reversed(gs),reversed(bk)):
        i,ok=b[j];out.append((g[0],g[1],pt[i:j],ok));j=i
    return out[::-1]
PIECES={'N13':('N13_cipher','N13_clear'),'N14':('N14_cipher','N14_clear'),'N11':('N11_cipher','N11_clear'),'V2':('V2_settled','V2_clear_p2'),'V3':('V3_settled','V3_clear_full'),'V1':('V1_settled','V1_clear_full')}
if __name__=='__main__':
    k,gr=ckey('key.tsv')
    if len(sys.argv)>1:
        a,b=ckey(sys.argv[1]); k.update(a); gr.update(b)
    al={}; occ=collections.defaultdict(list)
    for n,(c,p) in PIECES.items():
        a=align(cipher(f'copies/{c}.txt'),clear(f'copies/{p}.txt'),k); al[n]=a
        h=sum(x[3] is True for x in a);t=sum(x[3] is not None for x in a)
        print(n,'in place',h,'of',t,round(h/t,3))
        for i,(l,g,s,ok) in enumerate(a):
            L=i==0 or (a[i-1][3] is True); R=i==len(a)-1 or (a[i+1][3] is True)
            ctx=''.join(x[2] for x in a[max(0,i-3):i])+'['+s+']'+''.join(x[2] for x in a[i+1:i+4])
            occ[g].append((L and R,ok,s,l if l.startswith('V') else n+'.'+l,ctx))
    open('align.txt','w').write('\n'.join(f"{n} "+' '.join(f"{g}={s or '0'}{'' if ok else ('!' if ok is False else '?')}" for _,g,s,ok in a) for n,a in al.items()))
    print('--- signs without a value')
    for g in sorted((g for g in occ if g!='<>'),key=lambda g:-len(occ[g])):
        if k.get(alias.get(g,g)) is None: print(g,len(occ[g]),' | '.join(('*' if c else '')+f"{ctx} {l}" for c,ok,s,l,ctx in occ[g][:7]))
    print('--- valued signs out of place at a clean place twice or more, or in a third of places')
    for g in occ:
        if g=='<>': continue
        bad=[x for x in occ[g] if x[1] is False]
        if len(bad)*3>=len(occ[g]) and bad: print(g,k.get(alias.get(g,g)),len(bad),'/',len(occ[g]),' | '.join(('*' if c else '')+f"{ctx} {l}" for c,ok,s,l,ctx in bad[:5]))
