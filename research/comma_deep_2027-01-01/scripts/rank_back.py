"""Ranks backscan.py output. usage: rank_back.py back.tsv [rows]
Strength of a stretch = score + 4 * (words known only when turned - words known only as written); the letter score alone is topped by upside-down and ruined pages.
Prints counts per kind (rev+c1, rev+c2 are wrong keys: false alarms), then the best stretch of each page, at most 3 pages a book."""
import sys,collections
K=collections.defaultdict(list);N=int(sys.argv[2]) if len(sys.argv)>2 else 60
for s in open(sys.argv[1],encoding='utf8'):
    r=s.rstrip('\n').split('\t')
    if len(r)==16:
        k=int(r[3])-int(r[4]);K[r[0]].append((float(r[1])+4*k,k,r))
for k,R in K.items():print(k,len(R),'strength',{t:sum(a[0]>=t for a in R) for t in(20,25,30,35,40,50)},'| net words',{w:sum(a[1]>=w for a in R) for w in(1,2,3,4,5,6,8)},'| share of words turned >=.5 with 3+',sum(a[1]>=3 and a[1]>=.5*int(a[2][5]) for a in R))
def show(a):r=a[2];print(round(a[0]),r[1],r[2],f'{r[3]}/{r[4]}/{r[5]}',r[6].replace('Département des manuscrits, ','').replace('Bibliothèque nationale de France, ','')[-40:],r[7],f'p{r[9]} l{r[10]}-{r[11]}',r[12],r[13],'|',r[14][:90],'|>',r[15][:130],sep=' ')
def best(R,f):
    P={}
    for a in R:
        if f(a) and ((q:=(a[2][8],a[2][9])) not in P or P[q]<a):P[q]=a
    b=collections.Counter();o=[]
    for a in sorted(P.values(),key=lambda a:-a[0]):
        b[a[2][8]]+=1
        if b[a[2][8]]<=3:o.append(a)
    return o
for k in('rev','rev+v'):
    print('\n== strength',k);[show(a) for a in best(K[k],lambda a:a[1]>=2)[:N]]
    print('\n== half the words turned',k);[show(a) for a in best(K[k],lambda a:a[1]>=2 and a[1]>=.45*int(a[2][5]))[:N]]
