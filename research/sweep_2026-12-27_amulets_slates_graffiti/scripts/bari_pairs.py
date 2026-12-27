"""Bari letters as pairs (Ciancio's idea of a letter table entered by two letters): is there any trace of pairing?"""
import random,sys
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8'); random.seed(4)
rows=[''.join(l.split()[1:]) for l in open(sys.path[0]+'/bari.txt',encoding='utf-8')]; T=''.join(rows)
def rep(p): return len(p)-len(set(p))
def chi(a,b):
    A,B=Counter(a),Counter(b); n=len(a);m=len(b); return sum((A[k]*m-B[k]*n)**2/((A[k]+B[k])*n*m) for k in set(a)|set(b))
for off in (0,1):
    p=[T[i:i+2] for i in range(off,len(T)-1,2)]
    sh=[]
    for _ in range(2000):
        s=''.join(random.sample(T,len(T))); sh.append(rep([s[i:i+2] for i in range(off,len(s)-1,2)]))
    o=rep(p); print('start',off,'pairs',len(p),'different',len(set(p)),'repeats',o,'shuffled mean %.1f'%(sum(sh)/2000),'p(>=) %.3f'%(sum(x>=o for x in sh)/2000),Counter(p).most_common(8))
o=chi(T[0::2],T[1::2]); sh=[]
for _ in range(2000):
    s=random.sample(T,len(T)); sh.append(chi(s[0::2],s[1::2]))
print('first v second letters of the pairs: chi2 %.1f p %.3f'%(o,sum(x>=o for x in sh)/2000))
for per in range(2,21):   # periodic key: mean IC of the columns
    ic=lambda s: sum(v*(v-1) for v in Counter(s).values())/len(s)/(len(s)-1)
    v=sum(ic(T[i::per]) for i in range(per))/per; print(per,round(v,4),end='  ')
print()
p=[T[i:i+2] for i in range(0,456//2*2,2)][:156]; print('Ciancio reads the first half: pairs',len(p),'different',len(set(p)))
