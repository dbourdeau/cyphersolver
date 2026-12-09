import json,re,sys
body=open(sys.argv[1]).read()
k2=json.load(open(sys.argv[2]))
# extract rank blocks
r1=body.split('**Rank 1')[1].split('```text')[1].split('```')[0]
r2=body.split('**Rank 2')[1].split('```text')[1].split('```')[0]
theirs={}
for rk,blk in ((1,r1),(2,r2)):
    for m in re.finditer(r'(\d{3})=(..)([KA])',blk):
        theirs[(m.group(1),rk)]=(m.group(2),m.group(3))
print('theirs',len(theirs), sum(1 for v in theirs.values() if v[1]=='K'))
ours={}
for k,v in k2.items():
    c,r=k.split('|'); ours[(c,int(r))]=v
print('ours',len(ours),'multi',sum(1 for v in ours.values() if len(v)>1))
common=set(theirs)&set(ours)
agree=[k for k in common if theirs[k][0] in ours[k]]
agree1=[k for k in common if ours[k]==[theirs[k][0]]]
dis=[k for k in common if theirs[k][0] not in ours[k]]
print('common',len(common),'agree',len(agree),'agree-unique',len(agree1),'disagree',len(dis))
for g in 'KA':
    c=[k for k in common if theirs[k][1]==g]; a=[k for k in c if theirs[k][0] in ours[k]]
    print(g,len(c),len(a))
print('only theirs',len(set(theirs)-set(ours)),'only ours',len(set(ours)-set(theirs)),'union',len(set(ours)|set(theirs)))
for k in sorted(dis): print('DIS',k,'theirs',theirs[k],'ours',ours[k])
print('ONLY THEIRS',sorted((k,theirs[k]) for k in set(theirs)-set(ours)))
print('MULTI OURS in common',[(k,ours[k],theirs[k]) for k in common if len(ours[k])>1])
# reverse uniqueness conflicts: same bigram same rank different code
from collections import defaultdict
