import re,random,collections,math,json,sys,os
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
v=collections.defaultdict(collections.Counter)
for l in open(B+'/PAIRES-GLOSES.txt'):
    if l[0]=='#':continue
    for p in l.split():
        c,s=p.split('=')
        if '?' not in s: v[c][s]+=1
conf={c:dict(x) for c,x in v.items() if len(x)>1}
K={c:x.most_common(1)[0][0] for c,x in v.items() if len(x)==1 or x.most_common(2)[0][1]>x.most_common(2)[1][1]}
T=collections.defaultdict(str)
for l in open(B+'/CIBLES.txt'):
    if l[0]!='#': a,b=l.split(' ',1); T[a]+=re.sub(r'\D','',b)
sp=lambda s:[s[i:i+3] for i in range(0,len(s),3)]
if __name__=='__main__':
    cor=open(B+'/mesure/corpus_ru.txt').read(); t3=collections.Counter(cor[i:i+3] for i in range(len(cor)-2)); t2=collections.Counter(cor[i:i+2] for i in range(len(cor)-1))
    def sc(k,cs):
        r=''.join(k.get(c,' ') for c in cs); x=[math.log((t3[r[i:i+3]]+1)/(t2[r[i:i+2]]+32)) for i in range(len(r)-2) if ' ' not in r[i:i+3]]; return sum(x)/len(x)
    R={'cle':len(K),'conflits':conf}
    for name,ks in (('235',['235']),('157',['157']),('ensemble',['235','157'])):
        cs=[c for k in ks for c in sp(T[k])]; n=sum(c in K for c in cs); s=sc(K,cs); rnd=random.Random(1922); w=[]
        for _ in range(200):
            vals=list(K.values()); rnd.shuffle(vals); w.append(sc(dict(zip(K,vals)),cs))
        m=sum(w)/200; sd=(sum((x-m)**2 for x in w)/199)**.5
        R[name]=dict(codes=len(cs),couverts=n,couverture=round(n/len(cs),3),score=round(s,3),temoins_moy=round(m,3),sd=round(sd,3),temoin_max=round(max(w),3),z=round((s-m)/sd,2),rang=1+sum(x>=s for x in w))
    json.dump(R,open(B+'/mesure/RESULTAT.json','x'),ensure_ascii=False,indent=1); print(json.dumps(R,ensure_ascii=False,indent=1))
