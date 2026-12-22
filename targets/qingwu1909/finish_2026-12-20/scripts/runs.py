import csv, sys, os, collections
sys.path.insert(0, os.path.dirname(__file__))
from common import BASE
rows=list(csv.DictReader(open(os.path.join(BASE,'structure','pool.tsv'),encoding='utf8'),delimiter='\t'))
STRONG=('K1A','K3-M','K4','Y8','Y10','K2-I')
pts={}
for r in rows:
    s=r['sources'].split(',')
    if r['ctc']=='-': continue
    if any(x in STRONG for x in s) or ('K1B' in s and 'Yfk' in s):
        pts.setdefault(r['code'],[]).append((int(r['ctc']),r['char']))
data=sorted((v[0][0],c,v[0][1]) for c,v in pts.items() if len(v)==1)
st=collections.defaultdict(lambda:[0,0,0])
for i in range(len(data)):
    for j in range(i+1,len(data)):
        d=data[j][0]-data[i][0]
        if d>40: break
        if d==0: continue
        b=st[min(d,40)//5*5 if d>10 else d]
        b[0]+=1; b[1]+= data[i][1][:3]==data[j][1][:3]; b[2]+= data[i][1][:2]==data[j][1][:2]
for d in sorted(st): print(d, st[d][0], 'same row(3dig) %.2f'%(st[d][1]/st[d][0]), 'same page %.2f'%(st[d][2]/st[d][0]))
# print sorted listing
with open(os.path.join(BASE,'structure','by_ctc.tsv'),'w',encoding='utf8') as f:
    for c,w,ch in data: f.write(f'{c:04d}\t{w}\t{ch}\n')
print('--- same page pairs: |dWu| distribution vs CTC distance')
for i in range(len(data)):
    for j in range(i+1,len(data)):
        d=data[j][0]-data[i][0]
        if d>6: break
        if d==0: continue
        if data[i][1][:2]==data[j][1][:2]:
            print(d, data[i][2],data[i][0],data[i][1],'|',data[j][2],data[j][0],data[j][1], 'dWu',int(data[j][1])-int(data[i][1]))
