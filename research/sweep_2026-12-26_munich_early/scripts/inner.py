"""Where four or more of the outer images of a book were blank endleaves, shows the next three images inside at each end. Appends to inner.json"""
import json,re,os
from mdz import img,sheet,man
D=json.load(open('inner.json')) if os.path.exists('inner.json') else {}
T=[]
for l in open('seen.jsonl',encoding='utf8'):
    r=json.loads(l)
    if len(r['blank'])<4 or r['clm'] in D: continue
    t,L=man(r['bsb']); ns=[int(re.search(r'\((\d+)\)$',x)[1]) for x in r['shown']+r['blank']]+r['missing']; h=r['n']/2
    a=max([n for n in ns if n<h]); z=min([n for n in ns if n>h])
    v=[a+1,a+2,a+3,z-3,z-2,z-1]; D[r['clm']]=v
    for n in v:
        i=img(r['bsb'],n,540)
        if i: T.append((f"{r['clm']} {L[n-1]} ({n})",i.resize((430,int(i.height*430/i.width)))))
        else: print('failed',r['clm'],n)
json.dump(D,open('inner.json','w')); print(D)
for k in range(0,len(T),18): sheet(f'sheets/I{len(D)}_{k//18}.jpg',T[k:k+18],6)
