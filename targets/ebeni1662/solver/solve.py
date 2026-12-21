# Plants, shuffled control, and the ciphertext-only solution on R4947 + R4945 (E,F,A,B). R4946 (C,D) is not used.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *; import random,subprocess,json
from concurrent.futures import ThreadPoolExecutor
W=os.path.join(BASE,'work')+'/'; A=AL+' '; ix={c:i for i,c in enumerate(A)}
def run(name,seq,S,seeds=8,restarts=12):
    open(W+name+'.txt','w').write(f'{S} {len(seq)}\n'+' '.join(map(str,seq)))
    def one(s): 
        o=subprocess.run([W+'anneal',W+'lm.bin',W+name+'.txt',str(s),str(restarts)],capture_output=True,text=True).stdout.strip().split('\n')[-1].split(); return float(o[1]),[int(x) for x in o[2:]]
    with ThreadPoolExecutor(8) as ex: r=sorted(ex.map(one,range(1,seeds+1)),reverse=True)
    return r
words=[w for l,ws in parse() if l[0] in 'EFAB' for w in ws]
used=[s for s in SIGNS if any(s==x for w in words for x,_ in w)]; S=len(used); si={s:i for i,s in enumerate(used)}
seq=[S]
for w in words:
    seq+=[si[s] for s,_ in w if s!='_']+[S]
n=len(seq); print('target signs',n,'types',S)
# plants
hold=open(W+'plain_hold.txt').read(); rnd=random.Random(7); res=[]
for k in range(10):
    a=rnd.randrange(len(hold)-n-10); t=hold[a:a+n]; perm=list(range(24)); rnd.shuffle(perm); syms=list(range(S)); 
    enc={A[i]:perm[i] for i in range(24)}; q=[]
    for ch in t:
        if ch==' ': q.append(S)
        else: q.append(enc[ch] if rnd.random()>.03 else rnd.randrange(24))
    r=run(f'plant{k}',q,S); key=r[0][1]; ok=sum(1 for ch in t if ch!=' ' and A[key[enc[ch]]]==ch)/sum(ch!=' ' for ch in t); res.append(ok); print('plant',k,'score',r[0][0],'letters recovered',round(ok,3),flush=True)
print('plants >=0.95:',sum(x>=.95 for x in res),'of 10')
# shuffled control: signs shuffled, word lengths kept
for k in range(5):
    body=[x for x in seq if x!=S]; rnd.shuffle(body); it=iter(body); q=[S if x==S else next(it) for x in seq]
    print('shuffled',k,run(f'shuf{k}',q,S)[0][0],flush=True)
r=run('target',seq,S); print('target best scores',[round(x[0],3) for x in r]); 
key={used[i]:A[r[0][1][i]] for i in range(S)}; print(key)
json.dump({'score':r[0][0],'key':key,'agree_restarts':sum(x[1]==r[0][1] for x in r)},open(W+'machine_key.json','w'),ensure_ascii=False,indent=1); print('identical key in seeds:',sum(x[1]==r[0][1] for x in r),'of 8')
