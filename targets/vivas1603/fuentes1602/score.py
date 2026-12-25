"""score.py CIPHER CLEAR KEY [EXTRA] : decode, compare with the clear leaf, 200 shuffled keys, one verdict per code.
v (caron) and : (two dots) over a group count as the same mark; _ is ignored in the key; groups cut in the gutter (~) or doubtful (?) have no value."""
import sys,re,random
def norm(s):
    s=s.lower()
    for a,b in (('ç','z'),('ñ','n'),('ph','f')): s=s.replace(a,b)
    s=re.sub(r'c(?=[ei])','z',s)
    s=s.replace('h','').replace('v','u').replace('b','u').replace('w','u')
    s=re.sub('[yjx]','i',s); s=re.sub('[^a-z]','',s)
    return re.sub(r'(.)\1+',r'\1',s)
def toks(f):
    o=[]
    for l in open(f):
        if l.startswith('#'): continue
        for t in re.sub('<[^>]*>',' ',l).split()[1:]: o.append(t.replace('v',':').replace('_','').strip(','))
    return [t for t in o if t]
def load(f):
    k={};st={}
    for l in open(f):
        if l.startswith(('#','code')) or not l.strip(): continue
        p=l.rstrip('\n').split('\t') if '\t' in l else l.split()
        k[p[0]]=norm(p[1]); st[p[0]]=p[3] if len(p)>3 else 'n18'
    return k,st
def table(a,b):
    D=[list(range(len(b)+1))]
    for i,x in enumerate(a,1):
        r=[i]
        for j,y in enumerate(b,1): r.append(min(D[-1][j]+1,r[-1]+1,D[-1][j-1]+(x!=y)))
        D.append(r)
    return D
def dec(T,k):
    s='';own=[]
    for i,t in enumerate(T):
        for c in k.get(t,''):
            if s and s[-1]==c: own[-1].append(i); continue
            s+=c; own.append([i])
    return s,own
def sim(a,b): return 1-table(a,b)[-1][-1]/max(len(a),len(b),1)
def main(cf,pf,kf,ex=None):
    T=toks(cf); ref=norm(' '.join(l for l in open(pf) if l[0]!='#')); k,st=load(kf)
    if ex:
        k2,s2=load(ex)
        for c in k2:
            if c not in k: k[c]=k2[c]; st[c]=s2[c]
    s,own=dec(T,k); D=table(s,ref); i,j=len(s),len(ref); ok=[0]*len(T); n=[0]*len(T)
    for o in own:
        for t in o: n[t]+=1
    while i and j:
        if D[i][j]==D[i-1][j-1]+(s[i-1]!=ref[j-1]):
            if s[i-1]==ref[j-1]:
                for t in own[i-1]: ok[t]+=1
            i-=1;j-=1
        elif D[i][j]==D[i-1][j]+1: i-=1
        else: j-=1
    S=1-D[-1][-1]/max(len(s),len(ref)); cov=sum(t in k for t in T)/len(T)
    rnd=random.Random(20261223); ks=list(k); w=[]
    for _ in range(200):
        v=[k[c] for c in ks]; rnd.shuffle(v); w.append(sim(dec(T,dict(zip(ks,v)))[0],ref))
    print(cf,kf,ex or '','groups',len(T),'coverage %.3f similarity %.3f best shuffled %.3f'%(cov,S,max(w)))
    print('PASS' if cov>=.70 and S>=.60 and S>=max(w)+.20 else 'FAIL')
    by={}
    for t,o,m in zip(T,ok,n):
        if t in k: by.setdefault(st[t],{}).setdefault(t,[0,0]); by[st[t]][t][0]+=(o==m); by[st[t]][t][1]+=1
    for g in by:
        a=sum(x[0] for x in by[g].values()); b=sum(x[1] for x in by[g].values())
        print('status',g,': codes',len(by[g]),'always in place',sum(x[0]==x[1] for x in by[g].values()),'; occurrences in place %d/%d'%(a,b))
        print('   not in place:',' '.join(f'{c}={k[c]}({x[0]}/{x[1]})' for c,x in by[g].items() if x[0]<x[1]))
        if g in('proposed','n18'): print('   in place:',' '.join(f'{c}={k[c]}({x[1]})' for c,x in by[g].items() if x[0]==x[1]))
    print('no value:',' '.join(t for t in T if t not in k)); print(' '.join(k.get(t,'['+t+']') or '-' for t in T))
if __name__=='__main__': main(*sys.argv[1:])
