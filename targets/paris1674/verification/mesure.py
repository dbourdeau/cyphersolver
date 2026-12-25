# python3 -I -B mesure.py cle.tsv paires.tsv ; paires.tsv : id <TAB> groupes (points) <TAB> clair
# Choix fixes avant ouverture de 0007 : groupe sans valeur = '?', ne correspond a rien ;
# groupe marque ? = premiere lecture ; parmi les alignements de distance minimale, maximum d'identites.
import sys,random,re,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae'))
    return re.sub('[^a-z]','',s).replace('j','i').replace('v','u')
def ident(a,b):
    p=[(j,0) for j in range(len(b)+1)]
    for i,x in enumerate(a,1):
        q=[(i,0)]
        for j,y in enumerate(b,1):
            q.append(min((p[j-1][0]+(x!=y),p[j-1][1]-(x==y)),(p[j][0]+1,p[j][1]),(q[j-1][0]+1,q[j-1][1])))
        p=q
    return -p[-1][1]
key={}
for l in open(sys.argv[1],encoding='utf8'):
    if l[0]!='#' and l.strip():
        a=l.rstrip('\n').split('\t')
        if a[2]=='1': key[a[0]]=a[1].replace('v','u').replace('j','i')
segs=[]
for l in open(sys.argv[2],encoding='utf8'):
    if l[0]!='#' and l.strip():
        i,g,c=l.rstrip('\n').split('\t')[:3]
        g=re.findall(r'\[\.\.\.\]|\d+',re.sub(r'\[(?!\.\.\.)[^\]]*\]','',g))
        segs.append((i,g,norm(c)))
def score(k): return sum(ident([k.get(x,'?') for x in g],c) for _,g,c in segs)
tot=sum(len(g) for _,g,_ in segs); cov=sum(x in key for _,g,_ in segs for x in g)
for i,g,c in segs:
    d=[key.get(x,'?') for x in g]; print(i,''.join(d),'|',c,'|',ident(d,c),'/',sum(x in key for x in g),'/',len(g))
s=score(key); print('identiques',s,'couverts',cov,'groupes',tot,'score %.1f%%'%(100*s/max(cov,1)),'couverture %.1f%%'%(100*cov/max(tot,1)))
ok=True
for seed in (20261223,1,2):
    r=random.Random(seed); w=[]
    for _ in range(200):
        v=list(key.values()); r.shuffle(v); w.append(score(dict(zip(key,v))))
    print('graine',seed,'temoins max %.1f%%'%(100*max(w)/max(cov,1)),'moyenne %.1f%%'%(100*sum(w)/200/max(cov,1)),'>=reel',sum(x>=s for x in w)); ok&=max(w)<s
print('REUSSITE' if ok and s>=.9*cov and cov>=60 else 'ECHEC')
