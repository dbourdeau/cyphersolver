"""Decode the Bü 706 cipher groups with key.tsv and score them against the clear, as fixed in PROTOCOL.md.
usage: python3 score.py key.tsv cipher.tsv clear.txt [out_decode.txt]
cipher.tsv: passage <TAB> tokens separated by spaces; '|' = hand word division inside numbers; '?' after a token = doubtful;
{...} = word written in clear between the groups (ignored)."""
import sys,re,random
def norm(s):
    s=s.lower()
    for a,b in (('ä','a'),('ö','o'),('ü','u'),('ß','ss'),('ÿ','i'),('y','i'),('j','i'),('ck','k'),('tz','z'),('th','t'),('c','k'),('dt','t')): s=s.replace(a,b)
    s=re.sub(r'[^a-z]','',s)
    return re.sub(r'(.)\1+',r'\1',s)
def load(p):
    k={}
    for l in open(p,encoding='utf8').read().splitlines()[1:]:
        c,kind,v=l.split('\t')[:3]; k[c]=(kind,v)
    return k
def units(cip):
    out=[]
    for l in open(cip,encoding='utf8').read().splitlines():
        if not l.strip() or l[0]=='#': continue
        pid,t=l.split('\t'); t=re.sub(r'\{[^}]*\}',' | ',t); run=[]
        for x in t.split()+['|']:
            y=x.rstrip('?,.')
            if y.isdigit(): run.append(y); continue
            if run: out.append((pid,'num',run)); run=[]
            if y and y!='|': out.append((pid,'code',[y]))
    return out
def decode(u,k):
    r=[]
    for pid,t,g in u:
        if t=='num':
            r.append((pid,t,''.join(k.get(x,('?','_'))[1] for x in g)))
        else: r.append((pid,t,k.get(g[0],('?','??'))[1]))
    return [x for x in r if x[2]]
def same(t,w,c):
    a=norm(w.split()[0] if t=='code' and w.split() else w)
    if not a: return False
    if t=='num': return a==c
    n=min(4,len(a)); return a==c or (len(a)>=4 and c[:n]==a[:n])
def score(d,cl):
    n,m=len(d),len(cl); T=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n-1,-1,-1):
        for j in range(m-1,-1,-1):
            T[i][j]=max(T[i+1][j],T[i][j+1],1+T[i+1][j+1] if same(d[i][1],d[i][2],cl[j]) else 0)
    hit=[False]*n; i=j=0
    while i<n and j<m:
        if same(d[i][1],d[i][2],cl[j]) and T[i][j]==1+T[i+1][j+1]: hit[i]=True;i+=1;j+=1
        elif T[i+1][j]>=T[i][j+1]: i+=1
        else: j+=1
    return hit
def shuffled(k,rng):
    cls={}
    for c in k: cls.setdefault('n' if c.isdigit() else ('t' if len(c)==3 and c not in('stz','ktz') else 'w'),[]).append(c)
    q={}
    for cs in cls.values():
        v=[k[c] for c in cs]; rng.shuffle(v); q.update(zip(cs,v))
    return q
if __name__=='__main__':
    k=load(sys.argv[1]); u=units(sys.argv[2]); cl=[norm(w) for w in re.findall(r"[A-Za-zÄÖÜäöüßÿ]+",re.sub(r'(?m)^#.*$','',open(sys.argv[3],encoding='utf8').read()))]
    d=decode(u,k); h=score(d,cl); s=sum(h)/len(h)
    for c in('code','num'):
        x=[a for a,b in zip(h,d) if b[1]==c]; print(c,sum(x),'/',len(x))
    print('ALL',sum(h),'/',len(h),round(s,3))
    rng=random.Random(1801); cs=[]
    for _ in range(200):
        e=decode(u,shuffled(k,rng)); g=score(e,cl); cs.append(sum(g)/max(1,len(g)))
    print('controls max',round(max(cs),3),'mean',round(sum(cs)/200,3))
    print('PASS' if s>=.75 and s>=max(cs)+.30 else 'FAIL')
    print('missed:',[ (a[0],a[2]) for a,b in zip(d,h) if not b])
    if len(sys.argv)>4:
        pid=None; o=[]
        for a in d:
            if a[0]!=pid: pid=a[0]; o.append(f'\n[{pid}] ')
            o.append((a[2].upper() if False else a[2])+' ')
        open(sys.argv[4],'w',encoding='utf8').write(''.join(o).strip()+'\n')
