"""Pre-registered held-out test of the 34 untested K4 values (PREREG_K4b.md). python3 -I k4b_test.py"""
import csv, os, json, random
H=os.path.dirname(os.path.abspath(__file__)); T=os.path.join(H,'..','wt','targets','qingwu1909')
def rows(p):
    L=[l for l in open(p,encoding='utf8') if not l.startswith('#') and l.strip()]
    return list(csv.DictReader(L,delimiter='\t'))
K1={r['code']:r['char'] for r in rows(os.path.join(T,'frozen','K1_wu_key.tsv')) if r['grade'] in ('A','B') and r['code']!='1735'}
K4all={r['code']:r['char'] for r in rows(os.path.join(T,'item10_k4','freeze','K4.tsv'))}
OLD={'0356','1593','3695','3871','4922','6449','7364'}
K4={c:ch for c,ch in K4all.items() if c not in OLD and c not in K1}
V={'烟':'煙','于':'於'}; nv=lambda c:V.get(c,c)
ref=''.join(open(os.path.join(H,f),encoding='utf8').read().strip() for f in ('ref_267.txt','ref_item128_D.txt','ref_item129_D.txt'))
BG=set(nv(ref[i])+nv(ref[i+1]) for i in range(len(ref)-1))
bodies=[]
for cat in ('7146','7147','7151','7152'):
    R=list(csv.DictReader(open(os.path.join(T,'readings',f'T{cat}_reading.tsv'),encoding='utf8'),delimiter='\t'))
    bodies.append([r['group_used'] for r in R if r['layer']!='address'])
def score(k4):
    pairs=hits=0
    for b in bodies:
        for i in range(len(b)-1):
            a,c=b[i],b[i+1]
            if a not in k4 and c not in k4: continue
            x=k4.get(a) or K1.get(a); y=k4.get(c) or K1.get(c)
            if not x or not y: continue
            pairs+=1; hits+= (nv(x)+nv(y)) in BG
    return pairs,hits
p,h=score(K4)
rnd=random.Random(20261220); codes=list(K4); chars=list(K4.values()); perm=[]
for i in range(1000):
    rnd.shuffle(chars); perm.append(score(dict(zip(codes,chars)))[1]/max(1,p))
allc=sorted(set(g for b in bodies for g in b if g not in K1 and g not in K4all and '?' not in g))
rc=[]
for i in range(1000):
    pick=rnd.sample(allc,len(K4)); rc.append(score(dict(zip(pick,K4.values())))[1]/max(1,p))
res=dict(values=len(K4),pairs=p,hits=h,score=round(h/p,3) if p else None,perm_mean=round(sum(perm)/1000,3),perm_max=round(max(perm),3),
         random_codes_mean=round(sum(rc)/1000,3),random_codes_max=round(max(rc),3))
res['verdict']='undecided' if p<20 else ('pass' if h/p>=max(perm) and h/p>=3*sum(rc)/1000 else 'fail')
print(json.dumps(res,indent=1)); json.dump(res,open(os.path.join(H,'k4b_result.json'),'w'),indent=1)
