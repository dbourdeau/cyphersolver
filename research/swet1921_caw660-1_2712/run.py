import json,re,subprocess,random,sys,csv
W=sys.argv[1]; OR=json.load(open(W+'/orders_all.json'))
G=lambda n:[x for l in open(f'{W}/frozen/{n}.txt') if not l.startswith('#') for x in l.split()]
KEY={t:{r['pair']:r[c] for r in csv.DictReader(open(f'{W}/../../targets/{d}/key.tsv'),delimiter='\t',quoting=3)} for t,d,c in (('ru','swet1921','text'),('la','swet1921_latin','value'))}
CTR=re.compile('00(0(25|50|75)|1(00|25|50|75)|200)$')
def body(g): # without counters after the first 20 groups
    return [x for i,x in enumerate(g) if not (i>20 and CTR.match(x))]
def stream(b): # b: opener+body
    b=b[1:]; return ''.join((x[:2]+x[3:]) if i<10 else x for i,x in enumerate(b) if i not in(len(b)-3,len(b)-2))
def ev(tab,items):
    s='\n'.join(' '.join(map(str,o))and f"{len(o)} {' '.join(map(str,o))} {d}" for o,d in items)
    r=subprocess.run([W+'/swet',f'{W}/{tab}.f32','e'],input=s,capture_output=True,text=True); return [float(x) for x in r.stdout.split()]
def dec(tab,o,d):
    w=len(o);n=len(d);row=[None]*n
    for p,i in enumerate(i for c in o for i in range(c,n,w)): row[i]=d[p]
    return ''.join(KEY[tab].get(row[i]+row[i+1],'·') if '?' not in row[i]+row[i+1] else '·' for i in range(0,n-1,2))
def search(streams):
    best=(-99,)
    for tab in('la','ru'):
        it=[(r['order'],s[:len(s)-f],r,f) for s in streams for r in OR for f in range(5) if (len(s)-f)%2==0]
        for (o,d,r,f),x in zip(it,ev(tab,[(a,b) for a,b,_,_ in it])):
            if x>best[0]: best=(x,tab,o,d,r['codes'],f)
    return best
def shuf(g,rng):
    ids=[i for i in range(1,len(g))if not(i>20 and CTR.match(g[i]))]; v=[g[i] for i in ids]; rng.shuffle(v); h=list(g)
    for i,x in zip(ids,v): h[i]=x
    return h
def var188(g):
    # single copy of the repeated run
    out=[]
    i50=[i for i,x in enumerate(g) if i>20 and x=='00050']
    a,b=i50; run=b-a-1; first=g[a-run:a]; sec=g[a+1:b]
    m=[''.join(p if p==q else '?' for p,q in zip(x,y)) for x,y in zip(first,sec)]
    h=g[:a-run]+m+g[b+1:]
    for drop in(1,0):
        k=[x for x in h if x not in('09???','?????')] if drop else h
        c100=max(i for i,x in enumerate(k) if x=='00100')
        for end in(0,1):
            e=k[:-1] if end else k
            B=body(e); p100=len(body(e[:c100]))
            for gap in [None]+list(range(p100,len(B)-3)):
                q=B if gap is None else B[:gap]+['?????']+B[gap:]
                out.append(stream(q))
    return out
if __name__=='__main__':
    rng=random.Random(2712)
    for n,code,L in(('545','005',630),('809','033',886)):
        s=stream(body(G(n))); print(n,'stream',len(s),'label',L); s=s[:L]; o=[r['order'] for r in OR if r['codes']==[code]][0]
        x=ev('ru',[(o,s)])[0]
        a=[(rng.sample(o,len(o)),s) for _ in range(1999)]; b=[(o,''.join(rng.sample(s,len(s)))) for _ in range(1999)]
        print(n,'M1',x,'max random order',max(ev('ru',a)),'max shuffled',max(ev('ru',b))); print(dec('ru',o,s),'\n')
    g=G('749'); r=search([stream(body(g))]); nul=[search([stream(body(shuf(g,rng)))])[0] for _ in range(200)]
    print('M2 749',r[0],r[1],r[4],'fill',r[5],'null max',max(nul)); print(dec(r[1],r[2],r[3]),'\n')
    g=G('188'); print('streams',len(var188(g)),len(var188(g)[0])); r=search(var188(g)); print('M3 188',r[0],r[1],r[4],len(r[2]),'fill',r[5],len(r[3]),flush=True); print(dec(r[1],r[2],r[3]))
    keep=[i for i,x in enumerate(g)]
    def sh188(g):
        a,b=[i for i,x in enumerate(g) if i>20 and x=='00050']; run=b-a-1; h=list(g); ids=[i for i in range(1,len(g)) if not(i>20 and CTR.match(g[i])) and not a<i<b and g[i] not in('09???','?????')]
        v=[g[i] for i in ids]; rng.shuffle(v)
        for i,x in zip(ids,v): h[i]=x
        h[a+1:b]=[h[i] for i in range(a-run,a)]; return h
    nul=[search(var188(sh188(g)))[0] for _ in range(100)]; print('M3 null max',max(nul),'n',len(nul))
