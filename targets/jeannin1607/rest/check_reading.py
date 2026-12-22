#!/usr/bin/env python3
"""Checks READING against the mechanical decode, page by page, and counts the words."""
import re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from decode import *
A=sys.argv[1:] or ['key.tsv','signs.txt','reading.txt']
key=load_key(A[0]); pages={}
for r,c in decode(list(load_signs(A[1])),key):
    pages.setdefault(r.split('.')[0],[]).append(''.join(v for v,k in c if k=='v'))
sg={}
for r,t in load_signs(A[1]): sg[r.split('.')[0]]=sg.get(r.split('.')[0],0)+sum(1 for x in t if x[0]!='{')
rd={};p=None
for l in open(A[2],encoding='utf-8'):
    if l.startswith('#'): continue
    if l.startswith('=='): p=l.split()[1]; rd[p]=''
    elif p: rd[p]+=l
tot=[0]*6; ok=True
print('page signs words sure gloss-worded restored slips | match')
for p,t in rd.items():
    t=re.sub(r'\{[^}]*\}',' ',t)
    lit=re.sub(r'\[[^\]]*\]','',t); lit=re.sub(r'<([^:>]*):[^>]*>',r'\1',lit); lit=re.sub(r'~([^:~]*):[^~]*~',r'\1',lit)
    a,b=norm(lit.replace('ç','c')),norm(''.join(pages[p]).replace('#',''))
    b=b.replace('#','')
    if a!=b:
        ok=False; i=next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b))); print('  DIFF',p,a[max(0,i-25):i+20],'<>',b[max(0,i-25):i+20])
    pol=len(re.findall(r'<[^>]*>',t)); sl=len(re.findall(r'~[^~]*~',t)); u=re.sub(r'<[^>]*>|~[^~]*~',' ',t)
    w=[x for x in re.split(r"[\s,;:.'’]+",u) if re.search(r'\w',x)]
    res=sum('[' in x for x in w); sure=len(w)-res
    row=[sg[p],len(w)+pol+sl,sure,pol,res,sl]; tot=[x+y for x,y in zip(tot,row)]
    print(p,*row,'|',a==b)
print('all',*tot,'| sure %.3f'%(tot[2]/tot[1])); print('OK' if ok else 'MISMATCH')
