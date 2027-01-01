"""Rank runs.tsv: badly graded runs that the letter model finds far from the book's language, in books read well. usage: rank_signs.py runs.tsv out.tsv [n per book]"""
import sys,collections,numpy as np,re,unicodedata
R=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf8')];per=int(sys.argv[3]) if len(sys.argv)>3 else 3
B=collections.defaultdict(list)
for r in R:B[r[6]].append(r)
K=[]
for m,L in B.items():
    s=np.array([float(r[15]) for r in L]);med=np.median(s);sd=max(1.48*np.median(abs(s-med)),.08);k=[]
    for r,v in zip(L,s):
        t=r[17];lt=[c for c in unicodedata.normalize('NFD',t) if c.isalpha()];gk=sum(ord(c)>0x36f for c in lt)/max(len(lt),1);dg=sum(c.isdigit() for c in t)/max(len(t),1)
        bm,g=float(r[10]),float(r[11])
        ok=float(r[0])<1.1 or (float(r[1])<.9 and int(r[2])>6)
        if not ok or bm>1. or g<2.0 or v>-2.75 or len(lt)<40:continue
        same=max(collections.Counter(c.lower() for c in lt).values())/max(len(lt),1)
        if same>.3:continue
        y=max(v,-4.5);k.append((round((-2.5-y)*min(float(r[12]),200)**.5*(g-bm)/(1+len(L)/max(60,1)),2),round(gk,2),round(dg,2),*r))
    K+=sorted(k,reverse=True)[:per]
K.sort(key=lambda r:-r[0]);open(sys.argv[2],'w',encoding='utf8').writelines('\t'.join(map(str,r))+'\n' for r in K);print(len(R),'runs in',len(B),'books; kept',len(K),'in',len({k[9] for k in K}))
