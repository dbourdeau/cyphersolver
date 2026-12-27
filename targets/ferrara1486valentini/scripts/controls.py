# MIT licence. Frozen controls of CMP-FER-01 (result/controls.py), unchanged except the two paths. Run from the target folder: python scripts/controls.py
import random,sys
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from decode import KEY,toks
T=dict(toks('transcription/R1119_transcription_v1.0.txt'))
# expected value per cipher token, from the chancery slip Vestigia 1426 (opened only after the first-pass decode). '?'=no key value expected to match (sign not in key or slip gives no letter)
EXP={
'A':"? i n t e n d o l a ? f i r m ? t i o n e d ? u c a t i c i n q u ?".split(),
'B':"e m i ? ? ? a".split(),
'D':"? ? i l CON t e b e r n a r d i n o m a d i c t o l a i n t r ? t a d e s t r i g o n i o".split(),
'E':"n o n p a ss ? r e u i n t e m i ? ? i a d u c a t i".split(),
'F':"? ? ? o u o s t r o s o p r a t ? l e i n t r a t a ?".split()}
seq=[];exp=[]
for k in 'ABDEF':
    ts=[t for t in T[k] if t!='CLEAR']; assert len(ts)==len(EXP[k]),(k,len(ts),len(EXP[k]))
    seq+=ts; exp+=EXP[k]
    S=sum(KEY.get(t)==e for t,e in zip(ts,EXP[k])); N=sum(t not in KEY for t in ts); print(k,'tokens',len(ts),'S',S,'E',len(ts)-S-N,'N',N)
def score(key,s=seq): return sum(key.get(t)==e for t,e in zip(s,exp))
real=score(KEY); n=len(seq); N=sum(t not in KEY for t in seq)
print('TOTAL tokens',n,'S',real,'E',n-real-N,'N',N,'pct all %.1f'%(100*real/n),'pct in-key %.1f'%(100*real/(n-N)))
signs=list(KEY); vals=[KEY[s] for s in signs]
for seed in (20261112,7):
    r=random.Random(seed); ge=0; mx=0; tot=0
    for i in range(5000):
        v=vals[:]; r.shuffle(v); sc=score(dict(zip(signs,v))); ge+=sc>=real; mx=max(mx,sc); tot+=sc
    print('key-shuffle seed',seed,'>=real:',ge,'/5000 max',mx,'mean %.1f'%(tot/5000))
for seed in (20261112,7):
    r=random.Random(seed); ge=0; mx=0; tot=0
    for i in range(5000):
        s=seq[:]; r.shuffle(s); sc=score(KEY,s); ge+=sc>=real; mx=max(mx,sc); tot+=sc
    print('ciphertext-shuffle seed',seed,'>=real:',ge,'/5000 max',mx,'mean %.1f'%(tot/5000))
