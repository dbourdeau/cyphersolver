"""Pack cached outer-leaf images of books not yet packed into sheets of 10 (5x2). Leaves out near-blank pages, unlabelled boards and repeats. Args: max books"""
import json,os,re,sys,glob
from mdz import img,sheet,man
from ends_ink import ink
from PIL import Image,ImageStat
P=json.load(open('packed.json')) if os.path.exists('packed.json') else {}
T=[];k0=len(glob.glob('sheets/P*.jpg')); B=[]
for l in open('seen.jsonl',encoding='utf8'):
    r=json.loads(l)
    if r['clm'] in P or len(B)>=int(sys.argv[1]): continue
    B.append(r['clm']); t,L=man(r['bsb']); unl=sum(bool(re.match(r'^\(\d+\)$',x.strip())) for x in L)>len(L)*.6
    prev=None
    for f in r['shown']:
        n=L.index(f)+1
        if unl and n in(1,2,len(L),len(L)-1) and n in (1,len(L)): continue
        i=img(r['bsb'],n,540)
        if i is None or ink(i)<0.02 : continue
        s=list(i.convert('L').resize((16,16)).getdata())
        if prev and sum(abs(a-b) for a,b in zip(s,prev))/256<4: continue
        prev=s; T.append((f"{r['clm']} #{n} {f[:14]}",i))
for j in range(0,len(T),18):
    f=f'sheets/P{k0+j//18:03d}.jpg'; sheet(f,[(l,i.resize((430,int(i.height*430/i.width)))) for l,i in T[j:j+18]],6)
    for l,_ in T[j:j+18]: P.setdefault(l.split()[0],[]).append(f)
for b in B: P.setdefault(b,[])
json.dump(P,open('packed.json','w')); print(B)
