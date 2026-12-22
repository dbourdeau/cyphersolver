# After the solve (not blind): shifts found on one page only, applied to the other; same score, against the same solve on shuffled numbers.
import random,itertools,os
src=open(B+'/explore_shifts.py').read().split("for name,al in")[0]
__file__=B+'/explore_shifts.py'; exec(compile(src,'x','exec'),globals())
al='abcdefghiklmnopqrstuuxyz'
cut=next(i for i in range(len(M.runs)) if sum(map(len,M.runs[:i+1]))>=233)+1
G=[[1,2,3],[30,31,32],[33],[34,35,36,37]]; gi={i:g for g,q in enumerate(G) for i in q}
def sc(p,k):
    s=n=0
    for o in p:
        x=[None if c is None else al[(c[1]+k[gi[IDX[c[0]]]])%24] for c in o]
        for i in range(len(x)-2):
            t=x[i:i+3]; n+=1; s+=-6 if None in t else M.LP[''.join(t)]
    return s/n
def fit(p): return max(itertools.product(range(24),range(24),[0],range(24)),key=lambda k:sc(p,k))
a,b=M.runs[:cut],M.runs[cut:]
print('numbers',sum(map(len,a)),sum(map(len,b)))
for n,(x,y) in (('first part -> rest',(a,b)),('rest -> first part',(b,a))):
    k=fit(prep(x)); g=random.Random(4); q=prep(y); c=[]
    for _ in range(2000):
        m=list(range(24)); g.shuffle(m); c.append(sc([[None if z is None else (z[0],m[z[1]]) for z in o] for o in q],k))
    print('  held part, 2000 shuffled alphabets: mean %.3f best %.3f'%(sum(c)/2000,max(c)))
    print(n,k,'fit %.3f held %.3f'%(sc(prep(x),k),sc(prep(y),k)))
