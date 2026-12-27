"""Fetches again the images that failed in ends_batch.py and shows them. Writes retried.json"""
import json,os
from mdz import img,sheet
D=json.load(open('retried.json')) if os.path.exists('retried.json') else {}
T=[]
for l in open('seen.jsonl',encoding='utf8'):
    r=json.loads(l)
    for n in r['missing']:
        k=f"{r['clm']}:{n}"
        if k in D: continue
        i=img(r['bsb'],n,540); D[k]=bool(i)
        if i: T.append((k,i))
json.dump(D,open('retried.json','w')); print(D)
if T: sheet(f'sheets/R{len(D)}.jpg',T,min(6,len(T)))
