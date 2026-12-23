import json,re,difflib
from mesure import T,tab,n,score
raw=open('lecteur2.txt').read().split('DOUBTS')[0];R={};cur=None
for l in raw.splitlines():
    l=l.strip()
    if re.fullmatch(r'P\d\d',l):cur=l;R[cur]=[]
    elif l and cur:R[cur]+=l.split()
M={'1705_v546':['P01'],'1705_v549-550':['P02'],'1705_v329-330':['P03'],'1705_v476-478':['P04','P05','P06'],'1704_v97':['P07'],'1704_v172':['P08','P09'],'1704_v404':['P10'],'1704_v542':['P11'],'1704_v602':['P12']}
A={k:v['g'].split() for k,v in T.items()};A['1704_v602']=json.load(open('v602.json'))['g2'].split()
tot=ok=0
for k,ps in M.items():
    b=[x for p in ps for x in R[p]];bb=[x.replace('?','') for x in b];a=A[k];sm=difflib.SequenceMatcher(None,a,bb,False)
    e=sum(m.size for m in sm.get_matching_blocks());tot+=len(a);ok+=e
    print(k,'%d/%d'%(e,len(a)),'lecteur2',len(bb),'doutes',sum('?' in x for x in b),[(i,a[i:j],b[x:y]) for t,i,j,x,y in sm.get_opcodes() if t!='equal'])
print('total %d/%d = %.4f'%(ok,tot,ok/tot))
b=[x.replace('?','') for x in R['P10']];print('v404 chiffres du lecteur 2, meme table: %d/%d'%score(b,tab,n(T['1704_v404']['clair'])))
