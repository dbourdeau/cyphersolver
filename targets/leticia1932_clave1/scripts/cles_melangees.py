# Controle par cles melangees (protocole PROTOCOLE-CLES-MELANGEES.md). Usage : python3 -I scripts/cles_melangees.py [chemin/corpus-es1900-letters.txt]. Python pur.
import re,math,random,json
import os
HERE=os.path.dirname(os.path.abspath(__file__)); TARGET=os.path.dirname(HERE)
KEY=os.path.join(TARGET,'key_minguerra_clave1.tsv')
# Corpus not shipped: rebuild it with scripts/build_corpus_es1900.py from the books in verification/corpus-es1900-MANIFEST.json (Project Gutenberg, public domain), then pass its path as argv[1].
import sys
CORP=sys.argv[1] if len(sys.argv)>1 else os.path.join(TARGET,'verification','corpus-es1900-letters.txt')
key={}
for l in open(KEY,encoding='utf-8'):
    if l[0]=='#' or not l.strip(): continue
    a,b=l.rstrip('\n').split('\t'); key[int(a)]=b
nums=[]
for p in ('transcription_garv232_ff75-76_of13.txt','transcription_garv241_f46_no358.txt'):
    for l in open(os.path.join(TARGET,p),encoding='utf-8'):
        if l[0]=='#': continue
        l=re.sub(r'«[^»]*»',' ',l); nums+=[int(n) for n in re.findall(r'\d+',l)]
V=26
def lm_from(x):
    N=len(x);c=[[0]*(V**o) for o in range(5)]
    for i in range(N):
        c[1][x[i]]+=1
        if i>=1:c[2][x[i-1]*V+x[i]]+=1
        if i>=2:c[3][(x[i-2]*V+x[i-1])*V+x[i]]+=1
        if i>=3:c[4][((x[i-3]*V+x[i-2])*V+x[i-1])*V+x[i]]+=1
    prev=[(c[1][w]+1)/(N+V) for w in range(V)]
    for o in range(2,5):
        cur=[0.0]*(V**o)
        for ctx in range(V**(o-1)):
            row=c[o][ctx*V:(ctx+1)*V];tot=sum(row);ty=sum(1 for v in row if v>0);lam=tot/(tot+ty) if tot>0 else 0.0
            low=(ctx%(V**(o-2)))*V if o>2 else 0
            for w in range(V): cur[ctx*V+w]=lam*(row[w]/tot if tot>0 else 0.0)+(1-lam)*prev[low+w]
        prev=cur
    return [math.log(p) for p in prev]
L=lm_from([ord(c)-97 for c in open(CORP).read() if 'a'<=c<='z'])
def score(k):
    s=''.join(k[n] for n in nums if n<100 and n in k and len(k[n])==1 and 'a'<=k[n]<='z')
    x=[ord(c)-97 for c in s]
    return sum(L[((x[j-3]*26+x[j-2])*26+x[j-1])*26+x[j]] for j in range(3,len(x)))/(len(x)-3),len(x)
real,n=score(key)
single=[a for a in key if a<100 and len(key[a])==1 and 'a'<=key[a]<='z']
vals=[key[a] for a in single]; rnd=random.Random(20261217); W=[]
for _ in range(2000):
    v=vals[:]; rnd.shuffle(v); W.append(score({a:b for a,b in zip(single,v)})[0])
res={'lettres_decodees':n,'reel':real,'temoins_max':max(W),'temoins_moy':sum(W)/len(W),'temoins_min':min(W),'temoins>=reel':sum(1 for w in W if w>=real),'critere_reel>=-2.40':real>=-2.40}
res['verdict']='SUCCES' if res['temoins>=reel']==0 and res['critere_reel>=-2.40'] else 'ECHEC'
print(json.dumps(res,indent=1)); open(os.path.join(TARGET,'verification','RESULTAT-CLES-MELANGEES.json'),'w').write(json.dumps(res,indent=1))
