import re,sys,random,subprocess,numpy as np,collections
sys.path.insert(0,'scripts'); from common import AL
from concurrent.futures import ThreadPoolExecutor
A=AL+' '; ix={c:i for i,c in enumerate(A)}; N=25; rnd=random.Random(5)
txt=open('work/train.txt').read().split(); rnd2=random.Random(1)
x=''.join(w+(' ' if rnd2.random()<.22 else '') for w in txt)
v=np.array([ix[c] for c in x]); p=(np.bincount(v,minlength=N)+1.); p/=p.sum()
for k in (2,3,4):
    code=np.zeros(len(v)-k+1,int)
    for j in range(k): code=code*N+v[j:len(v)-k+1+j]
    c=np.bincount(code,minlength=N**k).astype(float).reshape(-1,N); b=np.tile(p.reshape(-1,N),(max(1,N**(k-1)//max(1,p.size//N)),1)); p=((c+5*b)/(c.sum(1,keepdims=True)+5)).ravel()
open('work/lm_seg.bin','wb').write(np.int32(N).tobytes()+np.log(p).astype('f4').tobytes())
t=''.join(l.split(' ',1)[1]+' ' if not l.rstrip().endswith('=') else l.rstrip()[:-1].split(' ',1)[1] for l in open('r4944/transcription.txt') if l[0] in 'GH')
t=re.sub(r'\{[^}]*\}',' | ',t).replace('[x]',' ')
toks=t.split(); C=collections.Counter(z for z in toks if z!='|'); used=sorted(C,key=lambda z:-C[z]); S=len(used); print(sum(C.values()),S,C.most_common())
seq=[S]
for z in toks:
    q=S if z=='|' else used.index(z)
    if q==S and seq[-1]==S: continue
    seq.append(q)
if seq[-1]!=S: seq.append(S)
def run(name,seq,S,seeds=8,re_=60):
    open(f'work/{name}.txt','w').write(f'{S} {len(seq)}\n'+' '.join(map(str,seq)))
    def one(s):
        o=subprocess.run(['work/ann2','work/lm_seg.bin',f'work/{name}.txt',str(s),str(re_)],capture_output=True,text=True).stdout.strip().split('\n')[-1].split(); return float(o[1]),[int(q) for q in o[2:]]
    with ThreadPoolExecutor(8) as ex: return sorted(ex.map(one,range(1,seeds+1)),reverse=True)
hold=open('work/plain_hold.txt').read().split()
body=[len(s.split()) for s in ' '.join('|' if q==S else 'x' for q in seq).split('|') if s.split()]
for k in range(8):
    i=rnd.randrange(len(hold)-400); h=''.join(hold[i:i+400]); segs=[];a=0
    for n in body: segs.append(h[a:a+n]); a+=n
    fr=collections.Counter(h[:a]); L=[c for c,_ in fr.most_common()]; hom={c:[c] for c in L}
    extra=S-len(L); j=0
    while extra>0: hom[L[j%6]].append(L[j%6]+str(extra)); extra-=1; j+=1
    names=[n for c in L for n in hom[c]]; q=[len(names)]; tr=[]
    for s in segs:
        for ch in s: q.append(names.index(rnd.choice(hom[ch]))); tr.append(ch)
        q.append(len(names))
    r=run(f'p44_{k}',q,len(names)); got=[A[r[0][1][z]] for z in q if z!=len(names)]
    print('plant',k,round(r[0][0],3),'letters',round(sum(g==b for g,b in zip(got,tr))/len(tr),3),flush=True)
for k in range(3):
    b=[z for z in seq if z!=S]; rnd.shuffle(b); it=iter(b); print('shuffled',run(f's44_{k}',[S if z==S else next(it) for z in seq],S)[0][0])
for sc,key in run('t44',seq,S)[:4]:
    print(round(sc,3),''.join('|' if z==S else A[key[z]] for z in seq)); print({used[i]:A[key[i]] for i in range(S)})
