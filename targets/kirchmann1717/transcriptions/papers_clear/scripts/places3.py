import json,random
G=[('0085L','3',130),('0088R','3',72),('0110R','3',69),('0110R','2',221),('0110R','4',18),('0044R','5',15),('0058L','6',6),('0058L','6',23),('0058L','5',6),('0110R','3',55),('0110R','3',43),
('0056R','3',None,'x208?'),('0056R','3',None,'124'),('0056R','6',None,'22a'),('0058L','6',None,'x211'),('0058L','6',None,'x263'),('0058L','6',None,'x218'),('0053L','4',None,'x212')]
def T(p,r):
    for l in open(f'work_t/{p}_settled.tsv'):
        c=l.rstrip('\n').split('\t')
        if c[0]==r: return c[3].split()
out=[];loc={}
def seq(t,s):
    h=[i for i in range(len(t)) if t[i:i+len(s)]==s]; assert len(h)==1,(s,h); return h[0]
find={'x208?':(['97','68','71','208'],3),'124':(['124'],0),'22a':None,'x211':(['x211','55'],0),'x263':(['x263','101','x218'],0),'x218':(['x263','101','x218'],2),'x212':(['x202','210','x212'],2)}
import sys; sys.path.insert(0,'scripts')
L=[]
for g in G:
    p,r=g[0],g[1]; t=T(p,r)
    if g[2] is not None: i=g[2]
    elif g[3]=='22a': i=[k for k in range(1,len(t)-1) if t[k]=='22' and t[k+1]=='94' and 'x213' in t[k+2:k+4]][0]
    else: s,o=find[g[3]]; i=seq(t,s)+o
    L.append((p,r,i,t))
random.seed(33); random.shuffle(L)
with open('settle/PLACES_Q3.tsv','w') as f:
    f.write('id\timage\tpage\tgroups before\twanted\tgroups after\n')
    for n,(p,r,i,t) in enumerate(L,57):
        q=f'Q{n:03}'; loc[q]=(p,r,i,t[i]); m=lambda x: '?' if x[0]=='{' else x.lstrip('~')
        f.write(f"{q}\tsources/raw/manteuffel1716_r2/695-05/{p[:4]}.jpg\t{'left' if p[4]=='L' else 'right'}\t{' '.join(map(m,t[max(0,i-6):i]))}\t***\t{' '.join(map(m,t[i+1:i+7]))}\n")
json.dump(loc,open('settle/LOC_Q3.json','w')); print(loc)
