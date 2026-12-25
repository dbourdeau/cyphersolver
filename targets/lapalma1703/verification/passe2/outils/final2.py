# APRES la mesure. (1) comptes de la cle sur la copie aveugle y3, trois lettres ; (2) transcription finale :
# copie y3, formule normalisee, puis pour chaque signe que le clair d'epoque contredit, leçon de y1 ou y2 si elle s'accorde avec lui.
import sys,re,json;sys.path.insert(0,'outils')
import mesure2 as q
from collections import Counter,defaultdict
R=q.m.rd; Y={y:R(f'lecteurs/{y}/copie_{y}.tsv') for y in ('y1','y2','y3')}
P={**R(q.T+'clair_A_principal.tsv'),**R(q.T+'clair_C_principal.tsv')}
for k,v in R(q.N+'interligne_n1.tsv').items():
    if k[0]=='B': P[k]=v
def cl(p):
    p=re.sub(r'(?i)\buel?n?\W*(groot|gro|gr)?\W*(\[\.\.\.\])?\W*achtb',' ',p); p=re.sub(r'\buw (groot|gro) achtb',' ',p); return re.sub(r'\[\.\.\.\]',' ',p)
P={k:cl(v) for k,v in P.items()}
def forme(s):
    s=re.sub(r'\bg([vq])[s5]\b',r'g\1s',s); s=re.sub(r'%[35][d8]\??(ez)(?!\w)',r'%3d\1',s); s=re.sub(r'%38\.',r'%3d.',s)
    return re.sub(r'(?<![\w\[%?])(\d+)(?=[ .,]|$)',lambda m:f'[{m[1]}]' if m[1] in('2','3','36') else m[1],s)
def sansf(s): return ' '.join(w for w in s.split() if not re.match(r'^(g[vq]s|plt|%3d(ez)?\??)$',re.sub(r'[?.,:;()#/]','',w)))
Y3={k:forme(v) for k,v in Y['y3'].items()}
N,_=q.m.apprend({k:sansf(v) for k,v in Y3.items()},P); NA,_=q.m.apprend({k:sansf(v) for k,v in Y3.items() if k[0]=='A'},{k:v for k,v in P.items() if k[0]=='A'})
for x in sorted(N,key=lambda x:-sum(N[x].values())): print(x,sum(N[x].values()),dict(N[x].most_common(5)),'| A',sum(NA[x].values()),dict(NA[x].most_common(3)))
VAL={'q':'e','v':'e','%':'a','u':'a','z':'b','3':'c','s':'d','2':'f','p':'g','d':'h','w':'ijy','b':'yij','5':'k','6':'l','o':'m','x':'n','f':'n','t':'o','8':'p','g':'uvq','l':'r','k':'s','e':'t','c':'w','7':'zs','i':'x'}
def signes(s):
    r=[];cr=0
    for i,c in enumerate(s):
        if c=='[':cr=1
        elif c==']':cr=0
        elif not cr and (c.isalnum() or c in '%#'): r.append((i,c))
    return r
corr=[];fin={}
sc=lambda x,y:2 if y in VAL.get(x,'') else -1
for k,s in Y3.items():
    L=list(s); sg=signes(s); form=set()
    for m in re.finditer(r'\S+',s):
        if not sansf(m[0]): form|=set(range(*m.span()))
    sg=[t for t in sg if t[0] not in form]; pl=list(''.join(q.m.clair(P[k])))
    al=q.m.dp([c for _,c in sg],pl,sc,-1.0); j=0;want={}
    for x,y in al:
        if x is not None:
            want[j]=y; j+=1
    alt={}
    for y in ('y1','y2'):
        o=forme(Y[y][k]); os=[c for _,c in signes(o)]; a3=signes(s); jj=0
        for x,c in q.m.dp([c for _,c in a3],os,lambda x,c:1 if x==c else -1,-1.0):
            if x is not None: alt.setdefault(a3[jj][0],{})[y]=c; jj+=1
    for n,(i,c) in enumerate(sg):
        w=want.get(n)
        if w and w not in VAL.get(c,''):
            for y in ('y1','y2'):
                z=alt[i].get(y)
                if z and w in VAL.get(z,''): L[i]=z; corr.append((k,i+1,c,z,y,w)); break
    fin[k]=''.join(L)
if len(sys.argv)>1:
    open(sys.argv[1],'x').write(''.join(f'{k}\t{v}\n' for k,v in fin.items()))
    open(sys.argv[2],'x').write('line\tposition\tthird_copy\tadopted\tfrom_copy\tclear_letter\n'+''.join('\t'.join(map(str,c))+'\n' for c in corr))
print(len(corr),Counter((c[2],c[3]) for c in corr).most_common())
reste=[]
