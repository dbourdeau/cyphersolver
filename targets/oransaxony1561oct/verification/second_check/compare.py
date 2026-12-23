M={'X':'xb','Z':'zb','w':'om','q':'fem','6':'sig','n':'n','L':'lam','P':'pi','D':'tri','e':'eps'}
def load(f,mine):
    o=[]
    for l in open(f):
        if l[0]=='#' or not l.strip(): continue
        t=l.split(); s=[]
        for a in t[1:]:
            if a in './~': continue
            if mine: q=a.endswith('?');b=a.rstrip('?');s.append((M.get(b,b),q))
            else: s.append((a,a=='??'))
        o.append((t[0],s))
    return o
A=load('my_copy.txt',1);B=load('tmp/theirs.txt',0)
n=d=0;from collections import Counter;c=Counter()
for (la,a),(lb,b) in zip(A,B):
    print(la,lb,len(a),len(b))
    for k,((x,q),(y,r)) in enumerate(zip(a,b)):
        n+=1;c[(x,y)]+=1
        if not(x==y or (x=='n' and y in('lamS','wed'))) or q or r: d+=1;print('   sign',k+1,'mine',x,'?'if q else'','theirs',y)
print(n,d);print({k:v for k,v in c.items() if k[0]!=k[1]})
print(Counter(y for l,b in B for y,_ in b))
