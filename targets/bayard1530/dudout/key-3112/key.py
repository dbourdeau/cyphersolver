"""Build the key from the glossed words of f. 7r, then measure it ONCE on f. 7v against 200 shuffled keys."""
import re,random,collections,sys,json
def norm(s): return s.lower().replace('u','v').replace('j','i').replace('y','i')
def lines(p):
    for l in open(p,encoding='utf8'):
        m=re.match(r'(L7[rv]\.\d+): *(.*)',l.strip())
        if m: yield m.group(1),m.group(2)
DBL={'pao':'ll','FRA':'ff','FGR':'nn','FAC':'ss','SED':'rr','{quare}':'mm','{Idcirco}':'cc'}  # tested as two-letter signs, see key
TWO={k for k in DBL}
def pairs():
    ev=collections.defaultdict(list); odd=[]
    segs=[]
    for k,b in lines('data/signs_gloss_7r.txt'):
        for s in b.split('|'):
            w,sg=[x.strip() for x in s.split('=',1)]
            if w!='_': segs.append((k,w,sg.split()))
    # pass 1: words with as many letters as signs. pass 2: a sign left in a word that is one or more letters longer
    val=collections.defaultdict(collections.Counter)
    todo=[]
    for k,w,sg in segs:
        n=norm(w)
        if len(sg)==1: ev[sg[0]].append((n,k,w))
        elif len(n)==len(sg):
            for a,c in zip(sg,n): ev[a].append((c,k,w))
        else: todo.append((k,w,sg))
    base={s:collections.Counter(x[0] for x in v).most_common(1)[0][0] for s,v in ev.items()}
    for k,w,sg in todo:
        n=norm(w)
        # cut n into len(sg) pieces of 0-2 letters that agree best with pass 1
        best={(0,0):(0,[])}
        for i,s in enumerate(sg):
            for j in range(len(n)+1):
                if (i,j) not in best: continue
                sc,p=best[i,j]
                for L in (1,2,0):
                    if j+L>len(n): continue
                    c=n[j:j+L]; b=base.get(s)
                    t=sc+(3 if c==b else (0 if L==1 else -1) if b is None else -2)+(0.5 if b is None and L==2 and len(set(c))==1 else 0)-(0.5 if L==2 and len(set(c))>1 else 0)
                    if (i+1,j+L) not in best or t>best[i+1,j+L][0]: best[i+1,j+L]=(t,p+[c])
        p=best[len(sg),len(n)][1]; odd.append((k,w,' '.join(sg),'.'.join(x or '0' for x in p)))
        for a,c in zip(sg,p): ev[a].append((c or '0',k,w))
    return ev,odd
def key(ev):
    out={}
    for s,v in ev.items():
        c=collections.Counter(x[0] for x in v); (a,n),=c.most_common(1); t=len(v)
        st='sure' if n>=3 and n/t>=.8 else 'probable' if (t==2 and n==2) or (t>=3 and n/t>=.6) else 'once' if t==1 else 'open'
        out[s]=(a if st!='open' else '?',n,t,st,dict(c))
    return out
def edits(dec,gl):
    """dec: letters; gl: gloss letters with '#', which matches any run for free. Returns edits and counted decoded letters."""
    INF=9e9
    D=[[(INF,0)]*(len(gl)+1) for _ in range(len(dec)+1)]; D[0][0]=(0,0)
    for i in range(len(dec)+1):
        for j in range(len(gl)+1):
            c=[]
            if i==0 and j==0: continue
            if j and gl[j-1]=='#':
                c.append(D[i][j-1])
                if i: c.append(D[i-1][j])
            else:
                if i and j: a=D[i-1][j-1]; c.append((a[0]+(dec[i-1]!=gl[j-1]),a[1]+1))
                if j: a=D[i][j-1]; c.append((a[0]+1,a[1]))
                if i: a=D[i-1][j]; c.append((a[0]+1,a[1]+1))
            D[i][j]=min(c)
    return D[-1][-1]
def measure(k):
    S=dict(lines('data/signs_7v.txt')); G=dict(lines('data/gloss_7v.txt')); E=T=0; det=[]
    for l in S:
        if G[l]=='none': continue
        d=''.join(k.get(s,'?') for s in S[l].split()).replace('0',''); g=norm(G[l].replace(' ',''))
        e,n=edits(d,g); m=max(n,len(g.replace('#',''))); E+=e; T+=m; det.append((l,e,m,d))
    return 1-E/T,E,T,det
if __name__=='__main__':
    ev,odd=pairs(); K=key(ev)
    if sys.argv[1]=='key':
        with open('data/key.tsv','w',encoding='utf8') as f:
            f.write('sign\tvalue\tagree\tplaces\tstatus\tall values seen\n')
            for s,(a,n,t,st,c) in sorted(K.items(),key=lambda x:(x[1][0],-x[1][1])): f.write(f"{s}\t{a}\t{n}\t{t}\t{st}\t{' '.join(f'{x}:{y}' for x,y in sorted(c.items(),key=lambda z:-z[1]))}\n")
        for o in odd: print(*o,sep=' | ')
    else:
        k={s:v[0] for s,v in K.items()}; a,E,T,det=measure(k)
        print(f'agreement {a:.4f}  edits {E} of {T} letters'); [print(*x) for x in det]
        r=random.Random(20261231); ss=sorted(k); W=[]
        for _ in range(200):
            v=[k[s] for s in ss]; r.shuffle(v); W.append(measure(dict(zip(ss,v)))[0])
        print(f'controls: best {max(W):.4f} mean {sum(W)/200:.4f}')
