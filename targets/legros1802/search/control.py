"""Blind control. Search for a key from random starts, knowing only the sign
transcription and a French phonetic word list (Lexique 3.83), no names, no context.
usage: python control.py Lexique383.tsv seed seconds [shuffle]   (seed 0 also prints the score of the proposed key and 3,000 random keys)
'shuffle' = null test: same signs in random order."""
import sys,math,random,time,csv
from signs import T,CONS,VOW
lex,seed,secs=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]); null=len(sys.argv)>4
R=random.Random(seed)
F={}
norm=str.maketrans({'O':'o','1':'5','9':'°','2':'°','j':'i','8':'y','w':'u'})
for r in csv.DictReader(open(lex,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
    f=float(r['freqfilms2'])+float(r['freqlivres']); p=r['phon'].translate(norm)
    if f<=0 or not p: continue
    F[p]=F.get(p,0)+f
    if p[-1] in 'pbtdkgfvszSZmnNlR': F[p+'°']=F.get(p+'°',0)+f*.3     # sounded final e
tot=sum(F.values()); W={p:math.log(f/tot) for p,f in F.items()}
OOV=math.log(1e-4); M=14
ON=['p','b','t','d','k','g','f','v','s','z','S','Z','m','n','N','l','R']+[a+b for a in 'ptkbdgf' for b in 'Rl' if a+b not in('tl','dl')]
VO=['a','@','y','u','°','o','§','E','e','5','i','yi','ua','io','ia','iE']
runs=[]
for t in T.values():
    cur=[]
    for s in t.split():
        if s[0]=='=': runs.append(cur);cur=[]
        else: cur.append(s.split('/'))
    runs.append(cur)
runs=[r for r in runs if r]
if null:
    fl=[s for r in runs for s in r]; R.shuffle(fl); i=0
    for k,r in enumerate(runs): runs[k]=fl[i:i+len(r)]; i+=len(r)
def text(c,v): return [''.join((c[s[0]] if s[0]!='.' else '')+v[s[1]]+(c[s[2]] if len(s)>2 else '') for s in r) for r in runs]
def seg(x):
    n=len(x); b=[0]+[-1e9]*n; bk=[0]*(n+1)
    for i in range(n):
        q=b[i]+OOV-3
        if q>b[i+1]: b[i+1]=q;bk[i+1]=i
        for j in range(i+1,min(n,i+M)+1):
            w=W.get(x[i:j])
            if w is not None and b[i]+w>b[j]: b[j]=b[i]+w;bk[j]=i
    return b[n],bk
def score(c,v): return sum(seg(x)[0] for x in text(c,v))
def show(c,v):
    o=[]
    for x in text(c,v):
        bk=seg(x)[1]; j=len(x); w=[]
        while j: w.append(x[bk[j]:j]); j=bk[j]
        o.append(' '.join(w[::-1]))
    return ' | '.join(o)
P={'an':'@','in':'5','on':'§','u':'y','ui':'yi','è':'E','é':'e','e':'°'}
tc={k:{'j':'Z','r':'R','tr':'tR','br':'bR'}.get(x,x) for k,x in CONS.items()}; tv={k:P.get(x,x) for k,x in VOW.items()}
if __name__=='__main__':
    true=score(tc,tv)
    if seed==0:
        print('proposed key',round(true,1),show(tc,tv))
        rs=[]
        for _ in range(3000):
            rs.append(score(dict(zip(CONS,R.sample(ON,len(CONS)))),dict(zip(VOW,R.sample(VO,len(VOW))))))
        rs.sort(); print('3000 random keys: best',round(rs[-1],1),'median',round(rs[1500],1))
    end=time.time()+secs; best=(-1e9,)
    while time.time()<end:
        c=dict(zip(CONS,R.sample(ON,len(CONS)))); v=dict(zip(VOW,R.sample(VO,len(VOW)))); s=score(c,v); N=14000
        for it in range(N):
            if time.time()>end: break
            tp=9*(1-it/N)+.4
            d,A=(c,ON) if R.random()<.55 else (v,VO)
            k=R.choice(list(d)); new=R.choice(A); old=d[k]; o=next((q for q in d if d[q]==new),None)
            if new==old: continue
            d[k]=new
            if o: d[o]=old
            z=score(c,v)
            if z>=s or R.random()<math.exp((z-s)/tp): s=z
            else:
                d[k]=old
                if o: d[o]=new
        if s>best[0]: best=(s,dict(c),dict(v))
    s,c,v=best; eq=sum(c[k]==tc[k] for k in c)+sum(v[k]==tv[k] for k in v)
    print('NULL' if null else 'text','seed',seed,'best',round(s,1),'elements equal to proposed',eq,'/',len(c)+len(v),show(c,v))
