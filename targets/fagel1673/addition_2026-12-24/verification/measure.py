import re,random,json
from decode import key,words,val
P={'87':(['8563_0087R'],['8563_0089R']),'121-122':(['8563_0121R','8563_0122L'],['8563_0123R']),'282-283':(['8563_0282R','8563_0283L'],['8563_0282margin']),
'295-297':(['8563_0295R','8563_0296L','8563_0296R','8563_0297L'],['8563_0300R']),'326-328':(['8563_0326R','8563_0327L','8563_0327R','8563_0328L','8563_0328R'],['8563_0330R','8563_0331L','8563_0331R','8563_0332L']),
'8564/171':(['8564_0171L'],['8564_0171L']),'8564/214':(['8564_0214R'],['8564_0214margin']),'8564/352-355':(['8564_0352R','8564_0353L','8564_0353R','8564_0354L','8564_0354R','8564_0355L'],['8564_0356R','8564_0357L','8564_0357R','8564_0358L'])}
def norm(s): return re.sub('[^a-z]','',s.lower().replace('ÿ','y').replace('ij','i').replace('y','i').replace('j','i').replace('v','u').replace('c','k').replace('w','uu'))
def clear(f,pages):
    t=''
    for l in open(f):
        if '|' in l and l.split('.')[0].strip() in pages: t+=l.split('|',1)[1].rstrip('\n')+' '
    t=re.sub(r'~~.*?~~','',t); t=re.sub(r'[()_^?]','',t)
    return [norm(w) for w in re.findall(r"[A-Za-zéèùüÿ']+",t) if norm(w)]
def lcs(a,b):
    p=[0]*(len(b)+1)
    for x in a:
        q=[0]
        for j,y in enumerate(b): q.append(p[j]+1 if x==y else max(p[j+1],q[j]))
        p=q
    return p[-1]
K=key('key_frozen.tsv')
def shuf(g):
    k={x:K[x] for x in K if x[0]=='word'}
    for ind in sorted({i for i,_ in K if i!='word'}):
        n=[x for x in K if x[0]==ind]; v=[K[x] for x in n]; g.shuffle(v); k.update(zip(n,v))
    return k
keys=[]
for seed in (20261224,1672):
    g=random.Random(seed); keys+=[shuf(g) for _ in range(200)]
if __name__=='__main__':
    for cp in ('C','E'):
        tot=n=0; ct=[0]*400
        for name,(c,q) in P.items():
            W=[w for w in words('transcription.txt',K,c) if w[1] and w[1]!='word' and w[2] and len(w[2])>=3]
            C=clear('copies/clear_%s.txt'%cp,q)
            f=lambda k:lcs([norm(val(k,t,x)) if '?' not in val(k,t,x) else '#' for _,t,x,_,_ in W],C)
            r=f(K); cc=[f(k) for k in keys]
            print(cp,name,'words>=3',len(W),'found',r,'%.3f'%(r/max(1,len(W))),'controls max',max(cc),'mean %.2f'%(sum(cc)/400))
            if name!='121-122': tot+=r;n+=len(W);ct=[a+b for a,b in zip(ct,cc)]
        print(cp,'ALL without 121-122:',tot,'/',n,'%.3f'%(tot/n),'controls max',max(ct),'%.3f'%(max(ct)/n))
