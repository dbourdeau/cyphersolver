import re,collections,random
nums=[]
for l in open('transcription.txt',encoding='utf8'):
    if l.startswith('#'): continue
    l=re.sub(r'^\d+\s','',l); l=re.sub(r'\[[^\]]*\]',' ',l); nums+=[int(x) for x in re.findall(r'\d+',l)]
nums=[n for n in nums if n<=110]
def ioc(xs):
    c=collections.Counter(xs); N=len(xs); return sum(v*(v-1) for v in c.values())/(N*(N-1))
rnd=random.Random(1)
vals=sorted(set(nums))
print('n',len(nums),'raw IoC',round(ioc(nums),4))
for b in (2,3,4,5,6):
    row=[]
    for o in range(b):
        x=ioc([(n-o)//b for n in nums])
        # null: same merge after randomly relabelling the distinct values within 8..103
        null=[]
        for _ in range(300):
            perm=dict(zip(vals,rnd.sample(range(8,104),len(vals))))
            null.append(ioc([(perm[n]-o)//b for n in nums]))
        mu=sum(null)/len(null); sd=(sum((v-mu)**2 for v in null)/len(null))**.5
        row.append(f'o={o}: {x:.4f} (null {mu:.4f}, z {((x-mu)/sd):+.1f})')
    print('block',b,' | '.join(row))
