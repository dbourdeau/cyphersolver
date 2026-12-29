"""python3 -I decode.py key.tsv cipher.txt [added-values.tsv ...] ; ~ = status T in key B v4, * = value added by us, <x|code> = value of the group without its letter, [code] = no value"""
import sys
k={}
for l in open(sys.argv[1],encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if len(p)>2 and p[1] and p[2] in 'SPT': k[p[0]]=p[1]+('~' if p[2]=='T' else '')
for f in sys.argv[3:]:
  for l in open(f,encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if p[0][:1].isdigit() and len(p)>2 and p[1]: k[p[0]]=p[1]+('' if p[1] in '.,:;' else '*')
for l in open(sys.argv[2]):
    a=l.split(); o=[]
    for t in a[1:]:
        t=t.rstrip('?'); b=t.split('_')[0]
        o.append(k[t] if t in k else '<%s|%s>'%(k[b],t) if b in k else '['+t+']')
    print(a[0],' '.join(o))
