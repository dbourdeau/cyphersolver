import json,re
e=json.load(open('early.json',encoding='utf8'))
have={l.split()[0] for f in ('list1.txt','list2.txt') for l in open(f)}
m={}
for l in open('map.tsv',encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)<3 or not p[1].isdigit(): continue
    x=re.search(r'Clm (\d+)$',p[2])
    if x: m[x[1]]=(p[0],int(p[1]))
c=[]
for k,r in e.items():
    txt=r[2]; s=k
    if s in m and s not in have: c.append((s,m[s],r[0],r[1],txt[:110].replace('\n',' ')))
print(len(have),len(c))
for x in c: print(x)
