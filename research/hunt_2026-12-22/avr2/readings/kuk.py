from num import X
import json,re,math,random,collections,sys
AL={'std':'абвгґдеєжзиіїйклмнопрстуфхцчшщьюя','юяь':'абвгґдеєжзиіїйклмнопрстуфхцчшщюяь','nog':'абвгдеєжзиіїйклмнопрстуфхцчшщьюя','nogюяь':'абвгдеєжзиіїйклмнопрстуфхцчшщюяь','йі':'абвгґдеєжзийіїклмнопрстуфхцчшщюяь','nogйі':'абвгдеєжзийіїклмнопрстуфхцчшщюяь'}
G=collections.Counter();U=collections.Counter()
for l in open('../ur/avr.jsonl',encoding='utf8'):
    r=json.loads(l); t=((r['NAME'] or '')+' '+(r['STEXT'] or '')).lower()
    if re.search('[ыэъё]',t): continue
    t=re.sub('[^'+AL['std']+']','',t); U.update(t)
    for i in range(len(t)-2): G[t[i:i+3]]+=1
S=sum(G.values()); B=collections.Counter()
for g,k in G.items(): B[g[:2]]+=k
def lp(g): return math.log((G[g]+.5)/(B[g[:2]]+16))
from functools import lru_cache
lp=lru_cache(None)(lp)
def dec(Y,k,a,base):
    o=[]
    for i,x in enumerate(Y):
        v=x-base-k[i%7]; o.append(a[v] if 0<=v<len(a) else '#')
    return ''.join(o)
def sc(t): return sum(lp(t[i:i+3]) if '#' not in t[i:i+3] else -12 for i in range(len(t)-2))/len(t)
def solve(Y):
    R=[]
    for nm,a in AL.items():
      for base in range(9,24):
        b=(-99,)
        for s in range(3):
            random.seed(s); k=[random.randrange(10) for _ in range(7)]; c=sc(dec(Y,k,a,base)); imp=1
            while imp:
                imp=0
                for j in range(7):
                    for v in range(0,12):
                        q=k[:]; q[j]=v; d=sc(dec(Y,q,a,base))
                        if d>c+1e-9: k,c,imp=q,d,1
            b=max(b,(c,k,nm,base))
        R.append(b)
    R.sort(reverse=True); return R[:4]
K=[int(x) for x in '12 15 34 85 25 46 40 36 70 29 35 39 39 42 89 97 18 45 41 29 22 26 41 27 31 15 25 17 26 21 28 26 53 55 37 43 42 62 53 17 24 40 35 42 25 27 38 26 54 57 63 21 28 49 36 46 51 53 40 46 23 43 37 44 25 35 29 35 17 51 99 43 25 44 15 25 23 26 66 35 26 76 42 19 33 25 26 21 28 42 48 13 42 31 53 50 41 28 81 24 29 12 52 62 73 51 54 55 12 15 16 12 10'.split()]
K3=[int(x) for x in '18 10 39 52 44 55 46 55 29 40 24 73 37 43 62 37 47 44 65 43 82 12 21 73 28 57 24'.split()]
if __name__=='__main__':
    Y=[x for x in X if 19<=x<=58]
    for b in solve(Y): print(b,dec(Y,b[1],AL[b[2]],b[3])[:700])
    Y=[x for x in K if 19<=x<=58]
    for b in solve(Y): print(b,dec(Y,b[1],AL[b[2]],b[3]))
