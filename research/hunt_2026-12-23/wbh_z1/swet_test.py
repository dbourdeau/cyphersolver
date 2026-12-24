"""SWET indicators, bank orders and tables on MLAWA, BULBA, VOLGA. python swet_test.py (from the worktree root)"""
import sys,os,random,itertools
from collections import Counter
sys.path[:0]=['targets/swet1921','research/hunt_2026-12-23/wbh_z1']
from transcriptions import T
from indicators import unpack,BANK,DIGIT
CNT={f'{i:05d}' for i in range(25,400,25)}
def ic(p): c=Counter(p); n=len(p); return 100*sum(v*(v-1) for v in c.values())/n/(n-1)
def untr(s,o):
    w=len(o); n=len(s); full,rem=divmod(n,w); cols=['']*w; i=0
    for c in o:
        L=full+(c<rem); cols[c]=s[i:i+L]; i+=L
    return ''.join(cols[c][r] for r in range(full+1) for c in range(w) if r<len(cols[c]))
def inv(o):
    v=[0]*len(o)
    for i,x in enumerate(o): v[x]=i
    return v
def best(s): 
    r=[]
    for k,o in BANK.items():
        for nm,q in(('o',o),('inv',inv(o))):
            u=untr(s,q); r.append((ic([u[i:i+2] for i in range(0,len(u)-1,2)]),k,nm))
    return sorted(r)[::-1][:3]
random.seed(1)
if __name__=='__main__':
    for k in T:
        g=[x for x in T[k].split() if x not in CNT]; g=[x if len(x)==5 else (x+'0'*5)[:5] for x in g]
        print('\n',k,len(g),'groups'); 
        for lab,h in(('after opener',g[1:]),('all',g)): print('  indicators',lab,unpack(h))
        s=''.join(g[1:]).replace('?','0'); print('  digits',Counter(s).most_common(),'pair IC as sent %.2f'%ic([s[i:i+2] for i in range(0,len(s)-1,2)]))
        print('  bank best',[(round(a,2),b,c) for a,b,c in best(s)])
        m=[]
        for _ in range(20):
            q=list(s);random.shuffle(q);m.append(best(''.join(q))[0][0])
        print('  shuffled digits, best of bank: max %.2f'%max(m))
    print('\npositive control: SWET dispatches of the edition')
    for n in ('207','411','305'):
        t=' '.join(l for l in open(f'targets/swet1921/texts/{n}/cipher.txt',encoding='utf8') if not l.startswith('#')).split()
        s=''.join(t[1:-3]+t[-1:]).replace('?','0').replace('-',''); 
        # indicators leave the text before transposition: third digit of the first ten groups, two late groups
        b=t[1:]; b=[v[:2]+v[3:] if i<10 else v for i,v in enumerate(b) if i not in(len(b)-3,len(b)-2)]; s=''.join(b).replace('?','0').replace('-','')
        print(n,unpack(t[1:])[6:],[(round(a,2),b,c) for a,b,c in max((best(s[:len(s)-f]) for f in range(5)),key=lambda r:r[0][0])])
    print('\nsame removal on ours, best over fill 0-4')
    for k in T:
        g=[x for x in T[k].split() if x not in CNT]; b=[(x+'0'*5)[:5] for x in g[1:]]
        b=[v[:2]+v[3:] if i<10 else v for i,v in enumerate(b) if i not in(len(b)-3,len(b)-2)]; s=''.join(b).replace('?','0')
        f=lambda s:max((best(s[:len(s)-f]) for f in range(5)),key=lambda r:r[0][0])
        m=[]
        for _ in range(10):
            q=list(s);random.shuffle(q);m.append(f(''.join(q))[0][0])
        print(k,[(round(a,2),b,c) for a,b,c in f(s)],'shuffled max %.2f'%max(m))
