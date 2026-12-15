# tolerant test: match at word level on the page, any token; position by fraction of page text; headword = line-initial token
import json,sys,re,difflib
import scan
from scan import *
COM=[w for w,_ in F.most_common(1200) if len(w)>1]
CS=set(COM)
def lv(i):
    t=get(i,'_hocr_searchtext.txt.gz').decode('utf8','replace').replace('ſ','s');ix=json.loads(get(i,'_hocr_pageindex.json.gz'))
    out=[]
    for a,b,*_ in ix:
        tx=re.sub(r"(?<=[A-Za-z])['’/´`\-](?=[A-Za-z])",'',t[a:b]);tx=re.sub(r'(?<=[A-Za-z]) - (?=[a-z])','',tx)
        c=[(m.group(1).lower(),m.start()/max(1,len(tx))) for m in re.finditer(r'(?:^|[\n.;,)\]] ?)\W{0,3}(?:[Tt]o )?([A-Za-z]{2,})(?=\s*[,.;]|\s)',tx)]
        if len(c)<15: out.append([]);continue
        m=Counter(x[:1] for x,_ in c).most_common(1)[0][0]
        c2=Counter(x[:2] for x,_ in c if x[0]==m).most_common(2)
        ok={k for k,n in c2}
        out.append([(x,f) for x,f in c if x[:2] in ok])
    return out
def run5(i):
    try:
        L=lv(i);n=len(L);S=[]
        for k in range(-10,90):
            s=c=0
            for p,e in C:
                q=p+k
                if 0<=q<n and len(L[q])>=5:
                    c+=1; f=e/57
                    s+=any(w in CS and abs(g-f)<.1 for w,g in L[q])
            S.append((s/c if c>=35 else -1,k,c))
        g=[x[0] for x in S if x[0]>=0]
        if len(g)<10:return(0,i,n)
        mu=sum(g)/len(g);sd=(sum((x-mu)**2 for x in g)/len(g))**.5 or 1;b=max(S)
        return((b[0]-mu)/sd,i,n,[round(x,2) for x in b],round(mu,2))
    except Exception as e:return(-1,i,str(e)[:40])
if __name__=='__main__':
    D=json.load(open('d3.json'));D.update({x['identifier']:x for x in json.load(open('dl2.json'))})
    z=[eval(l) for l in open('scan4.out')];zero=[r[1] for r in z if r[0]==0]
    for l in open('scan2.out'):
        zero.append(eval(l)[1])
    ids=[i for i in dict.fromkeys(zero) if re.search('english|spelling|pronounc|entick|walker|sheridan|perry|johnson|bailey|dyche|fenning|barclay|anglo|anglois|ingles',str(D.get(i,{}).get('title')),re.I)]
    with ThreadPoolExecutor(5) as ex:R=list(ex.map(run5,ids))
    # positive control
    import random
    for i in ['acompletedictio00unkngoog','10523013bsb']:
        L=lv(i);random.seed(2);P=[]
        for _ in range(800):
            q=random.randrange(40,len(L)-30);o=[(w,f) for w,f in L[q] if w in CS]
            if o:P.append((q-10,max(1,int(random.choice(o)[1]*57))))
        sv=scan.C;globals()['C']=P[:62];print('control',run5(i));globals()['C']=sv
    print(len(ids),'zero',sum(r[0]==0 for r in R),'err',sum(r[0]<0 for r in R))
    for r in sorted(R,key=lambda r:-r[0])[:16]:print(r,str(D[r[1]]['title'])[:45],str(D[r[1]].get('date'))[:4])
    b=[r for r in R if r[0]>0]
    print('by hit rate');
    for r in sorted(b,key=lambda r:-r[3][0])[:12]:print(r,str(D[r[1]]['title'])[:45],str(D[r[1]].get('date'))[:4])
