"""python -X utf8 scripts/key.py > key.tsv   -> the dictionary of read.py as a table, with the number of places of every coded word"""
import re,collections
src=open('scripts/read.py',encoding='utf8').read(); ns={}; exec(src[:src.index('for l in open(')],ns)
cnt,one=ns['cnt'],ns['one']; n=collections.Counter(); R={}
for l in open('transcription.txt',encoding='utf8'):
    for w in l.split()[1:]:
        b=dict(cnt); r=one(w); k=[x for x in cnt if cnt[x]!=b.get(x,0)][0]
        if k=='clear': continue
        w=w.lower().strip('.,'); w=ns['FIX'].get(w,w); w={'ézi':'ezi','flézo':'flezo'}.get(w,w); n[w]+=1; R[w]=(k,r)
G={'A':'firm','B':'likely','guess':'guess','-':'open'}; o=list(G)
print('code\tstate\tmeaning\tplaces')
for w in sorted(R,key=lambda w:(o.index(R[w][0]),-n[w],w)):
    k,r=R[w]; v='' if k=='-' else (r[len(w)+2:-1] if k=='guess' else r).rstrip('?'); print(w,G[k],v,n[w],sep='\t')
