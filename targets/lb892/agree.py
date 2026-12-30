"""How far do the two copies of LB 892 agree? Lines aligned sign by sign; chance level = second copy's lines paired with the wrong lines."""
import random
def rd(f): return {l.split()[0]:l.split()[1] for l in open(f,encoding='utf-8') if l.strip() and l[0]!='#'}
a,b=rd('signs.txt'),rd('signs_second.txt'); K=[k for k in a if k[0] in 'AB']
def al(x,y):   # best global alignment; returns matches, compared pairs of clear signs
    D={(0,0):(0,0,0)}
    for i in range(len(x)+1):
        for j in range(len(y)+1):
            c=[]
            if i and j:
                s,m,n=D[i-1,j-1]; q='?' in (x[i-1],y[j-1]); e=x[i-1]==y[j-1] and not q; c.append((s+(0 if q else 2 if e else -.5),m+e,n+(not q)))
            if i: s,m,n=D[i-1,j]; c.append((s-1,m,n))
            if j: s,m,n=D[i,j-1]; c.append((s-1,m,n))
            if c: D[i,j]=max(c)
    return D[len(x),len(y)][1:]
def tot(p): r=[al(a[k],b[q]) for k,q in p]; return sum(x[0] for x in r),sum(x[1] for x in r)
m,n=tot([(k,k) for k in K]); print(f'agree {m} of {n} compared signs = {m/n:.0%}')
r=random.Random(1);v=[]
for _ in range(300):
    q=K[:]
    while any(x==y for x,y in zip(K,q)): r.shuffle(q)
    m2,n2=tot(zip(K,q));v.append(m2/n2)
print(f'wrong lines paired: mean {sum(v)/300:.0%}, highest {max(v):.0%}')
for k in K: m,n=al(a[k],b[k]); print(k,a[k],b[k],f'{m}/{n}')
