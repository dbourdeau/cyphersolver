"""How many copying errors can the plain-substitution solver survive on a text of the length, phrase lengths and vocabulary of Arabe 2698 v.78?"""
import sys,random,collections,numpy as np
from concurrent.futures import ProcessPoolExecutor
from fast import anneal,MN
rd=lambda f:[g.split() for g in ' '.join(open(f).read().replace('{','').replace('}','').split()).split('/') if g.split()]
LEN=[len(g) for g in rd('../transcription.txt')]
B='''فترس احرفهم رسا طبيعيا ثم تعد الاحرف وتنظر ان كانت مزوجة فتكسر الاحرف اربعة وان كانت مفردة فتكسرهم خمسة اسطر ثم تنظم بالعرض فيخرج له كل اسم مركب من اربع طبايع من غير تكلف لان الصناعة في رس الاحرف من السن من حروف الميزان والاسم واليوم والساعة والكوكب من اول السن قبل التكسير فتخرج الاسما منظومة من غير تكلف من نار وهوا وما وتراب فاعلم وهذه صفة التركيب وكيفية خروج العون والاسما والقسم من اربع طبايع وقد رمزنا كيف رس الاحرف حتى يخرج الاسم من اربع طبايع على التركيب الطبيعي فهذا هو علم الحرف وصفة تركيبه وانما قلنا بالصريح في الرسايل تغييبا ليلا يطلع عليه المجرمون المفسدون فيملكون به البلاد والعباد لان كل من اراد طرد الوحوش والطيور والاعدا او جلبهم او ما اراد من خير او شر وركبه على هذا الوضع'''.replace(' ','').replace('ى','ي').replace('ة','ه')
def solve(segs,R=24,I=60000):
    segs=[g for g in segs if len(g)>3]; sy=[c for c,_ in collections.Counter(c for g in segs for c in g).most_common()]; ix={c:i for i,c in enumerate(sy)}
    x=np.array([ix[c] for g in segs for c in g]); sg=np.array([0]+list(np.cumsum([len(g) for g in segs]))); n=sum(len(g)-3 for g in segs); lp=MN.lp.astype(np.float64)
    c,k=max((anneal(x,sg,lp,MN.A,len(sy),0,I,r,8.0,-1) for r in range(R)),key=lambda t:t[0]); return c/n,{s:MN.alpha[k[ix[s]]] for s in sy}
def job(a):
    kind,p,start=a; rng=random.Random(start*1000+int(p*100)); t=[c for c in B[start:start+sum(LEN)] if c in MN.alpha]; clean=list(t); L=sorted(set(t))
    if kind=='wrong sign': t=[rng.choice(L) if rng.random()<p else c for c in t]
    if kind=='dropped or added':
        o=[]
        for c in t:
            r=rng.random()
            if r<p/2: continue
            o.append(c)
            if r>1-p/2: o.append(rng.choice(L))
        t=o
    if kind=='signs merged':
        f=[c for c,_ in collections.Counter(t).most_common()]; m={}; r=f[4:]; rng.shuffle(r)
        for i in range(int(p)): m[r[2*i]]=r[2*i+1]
        t=[m.get(c,c) for c in t]
    s=[];i=0
    for l in LEN: s.append(t[i:i+l]); i+=l
    sc,k=solve(s); return kind,p,sc,sum(k.get(c)==c for c in t)/len(t)
if __name__=='__main__':
    J=[(k,p,s) for k,ps in (('wrong sign',(0,.05,.1,.15,.2)),('dropped or added',(.05,.1,.2)),('signs merged',(2,4,6))) for p in ps for s in (0,60,120,180)]
    D=collections.defaultdict(list)
    with ProcessPoolExecutor(6) as ex:
        for k,p,sc,ok in ex.map(job,J): D[k,p].append((round(sc,2),round(100*ok)))
    for (k,p),v in D.items(): print(f'{k:18s} {p:<5} score, % letters right:',v)
    s=rd('../transcription.txt'); m=[[{'G':'B'}.get(c,c) for c in g] for g in s]
    print('2698 as copied',round(solve(s)[0],2),'| B=G',round(solve(m)[0],2),'| backwards',round(solve([g[::-1] for g in m])[0],2))
