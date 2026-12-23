import re,random,sys,runpy
d=sys.argv[1]; KEY=runpy.run_path(d+'/protocole/cle.py')['KEY']
N=lambda s:re.sub('[^a-z*]','',s.lower().replace('v','u').replace('j','i').replace('y','i'))
def seq(lines,key):
    o=[]
    for l in lines:
        b=l.split(None,1)[1]
        b=re.sub(r'<pt>',' ',b)
        for m in re.finditer(r'\{([^}]*)\}|<([^>]*)>|([^\s{}<>]+)',b):
            if m.group(1) is not None: o+=[(c,0) for c in N(m.group(1))]
            elif m.group(2) is not None: o.append(('*',1))
            else:
                for t in m.group(3).split('.'):
                    t=t.strip('?')
                    if t: o+=[(c,1) for c in N(key.get(t,'*'))]
    return o
def score(o,ref):
    n,m=len(o),len(ref); D=[[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0]=i
    D[0]=list(range(m+1))
    for i in range(1,n+1):
        x=o[i-1][0]; p=D[i-1]; q=D[i]
        for j in range(1,m+1):
            a=p[j-1]+(x!=ref[j-1]); b=p[j]+1; c=q[j-1]+1
            q[j]=a if a<=b and a<=c else (b if b<=c else c)
    i,j=n,m; ok=0
    while i and j:
        e=o[i-1][0]!=ref[j-1]
        if D[i][j]==D[i-1][j-1]+e:
            ok+=(not e) and o[i-1][1]; i-=1;j-=1
        elif D[i][j]==D[i-1][j]+1: i-=1
        else: j-=1
    return ok/sum(f for _,f in o)
if __name__=='__main__':
    L=[l.strip() for l in open(d+'/aveugle2/TRANSCRIPTION-C.txt') if re.match(r'F\d+\.\d',l)]
    ref=N(open(d+'/aveugle3/CLAIR-D.txt').read())
    o=seq(L,KEY); s=score(o,ref); print('lettres chiffrées',sum(f for _,f in o),'ref',len(ref),'score %.4f'%s)
    R=random.Random(1391); T=[]
    for _ in range(200):
        v=list(KEY.values()); R.shuffle(v); T.append(score(seq(L,dict(zip(KEY,v))),ref))
    print('témoins max %.4f moy %.4f'%(max(T),sum(T)/len(T))); print('PASS' if s>=.80 and s-max(T)>=.30 else 'FAIL')
