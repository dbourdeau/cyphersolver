import json,random,sys
sys.path.insert(0,'.')
from align import load
def ed(a,b):
    r=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        n=[i]
        for j,y in enumerate(b,1): n.append(min(r[j]+1,n[-1]+1,r[j-1]+(x!=y)))
        r=n
    return r[-1]
K={k:v['value'] for k,v in json.load(open('key.json')).items()}; P=open('plain_heldout.txt').read().strip()
acc=lambda t:1-ed(t,P)/max(len(t),len(P))
for c in 'AB':
    S=[s for _,_,s in load(f'copies/heldout_{c}.txt')]; dec=lambda k:''.join(k.get(s,'?') for s in S)
    t=dec(K); rnd=random.Random(1521); w=[]
    for _ in range(200):
        v=list(K.values()); rnd.shuffle(v); w.append(acc(dec(dict(zip(K,v)))))
    print(c,'signs',len(S),'decoded',len(t),'plain',len(P),'edit',ed(t,P),'accuracy',round(acc(t),4),'best of 200',round(max(w),4),'mean',round(sum(w)/200,4),'PASS' if acc(t)>=.85 and acc(t)>=max(w)+.3 else 'FAIL')
    open(f'decoded_heldout_{c}.txt','w').write(t+'\n')
