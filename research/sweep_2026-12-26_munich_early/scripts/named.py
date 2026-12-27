"""Finds and shows the leaves that catalogues name for secret writing or runes, where a scan number is known"""
import re,json
from mdz import man,img,sheet
W='6373:35r 6373:35v 6396:99r 14000:126r 14143:135v 14350:162r 14355:4v 14367:226v 14386:5r 6427:0 6430:0 6242:165r 18547b:185v 6224:0 18922:0'.split()
M={}
for f in('list1.txt','list2.txt','list3.txt'):
    for l in open(f): a=l.split(); M[a[0]]=a[1]
for l in open('map.tsv',encoding='utf8'):
    p=l.rstrip('\n').split('\t'); x=len(p)>2 and re.search(r'Clm (\d+[a-c]?)$',p[2])
    if x: M.setdefault(x[1],'bsb'+p[0].zfill(8))
for k,x in json.load(open('bstk.json',encoding='utf8')).items():
    m=re.match(r'Signatur Clm (\d+ ?[a-c]?)\b',x['text']); ids=[y for y in x.get('bsb',[]) if y.startswith('bsb') and y not in('bsb00008252','bsb00008253')]
    if m and ids: M.setdefault(m[1].replace(' ',''),ids[0])
T=[]
for w in W:
    c,f=w.split(':')
    if c not in M: print(c,'no scan number'); continue
    if f=='0': print(c,M[c],'no leaf given'); continue
    t,L=man(M[c]); h=[n for n,l in enumerate(L,1) if re.match(rf'{f}\b',l)]
    if not h:
        g=int(re.match(r'\d+',f)[0]); print(c,M[c],'no folio labels',len(L),L[4:6]); continue
    i=img(M[c],h[0],1000); print(c,f,h[0],bool(i),t[-60:])
    if i: T.append((f'{c} f.{f} #{h[0]}',i))
for k in range(0,len(T),4): sheet(f'sheets/N{k//4}.jpg',T[k:k+4],4)
