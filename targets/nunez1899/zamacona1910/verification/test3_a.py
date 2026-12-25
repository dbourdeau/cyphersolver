import sys,os,re,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import test1_a as T
D=sys.argv[1]; F=sys.argv[3]
V={}
for l in open(D+'/paires_par_piece.txt',encoding='utf8'):
    a,r=l.rstrip().split(': ',1)
    for x in r.split('; '):
        w,v=x.split('=',1); V.setdefault(T.norm(w.replace(' ','')),{}).setdefault(v,[]).append(a)
K=T.cle(); K.update({w:max(d,key=lambda v:len(d[v])) for w,d in V.items()})
def cl(f):
    d={};c=None;cab=[]
    for l in open(D+'/'+f,encoding='utf8'):
        m=re.match(r'\[(\d+)\.',l)
        if m: c=m.group(1); d[c]=''; continue
        if l[:2]=='C:': cab+=[T.norm(w) for w in l[2:].split()]
        if l[:2] in('H:','S:','C:','N:') or not c: continue
        d[c]+=l
    r={}
    for k,t in d.items():
        t=re.sub(r'\{x:[^}]*\}','',t); t=re.sub(r'\{ins:([^}]*)\}',r'\1',t); t=re.sub(r'-\n\s*','',t)
        r[k]=[x for x in(T.norm(w) for w in re.split(r'[\s:;,]+|\.(?=[A-Za-z])',t)) if x]
    return r,cab
CL,c166=cl(F)
T.CL.clear(); T.CL.update(CL)
T.cab['14']=T.cab['14']+T.cab['15']+T.cab['16']; T.cab['166']=c166
T.P.clear(); T.P.update({'14':'22','119':'121','123':'124','130':'133','153':'154','166':'166','168':'169','185':'186','191':'192','225':'199','226':'197','227':'195'})
det=[]; ok,n=T.mesure(K,{},det)
print(F,'dictionnaire',len(K),'| accord',ok,'/',n,round(ok/n,3))
C={}; rnd=random.Random(1910); ks=list(K); vs=[K[k] for k in ks]; R=[]
for _ in range(int(sys.argv[2])):
    rnd.shuffle(vs); a,b=T.mesure(dict(zip(ks,vs)),C); R.append(a/b)
R.sort(); print('temoins',len(R),'max',round(R[-1],3),'mediane',round(R[len(R)//2],3))
for a in T.P: print(a,sum(1 for d in det if d[0]==a and d[3]!='-'),'/',sum(1 for d in det if d[0]==a))
for a,x,v,w in det:
    if w=='-': print('ECART',a,x,v)
