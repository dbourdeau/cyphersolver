"""Unmatched stretches dated 1200+ or undated: pull the text and measure each. arg: part 0-7"""
import sys,json,re,collections
from un import *
k=int(sys.argv[1])
L=[x for x in R if x['st']=='none' and y(x)>=1200]
if k<0:
    print(len(L),len({x['i'] for x in L}),collections.Counter((str(x['nb'])[:2]) for x in L),collections.Counter(x['lang'] for x in L));sys.exit()
ids=sorted({x['i'] for x in L});mine=set(ids[k::8]);o=[]
M1=re.compile(r'\b(ego|me|mihi|m[iı]ch[iı]|nos|nobis|meus|mea|scripsi|scribo|uidi|rogat|rogaui|frater|fratres|amice|lector|opusculum|dilect)',re.I)
for x in L:
    if x['i'] not in mine: continue
    d=rec(x['i']);p0=int(x['start']*4000);p1=int((x['start']+x['len'])*4000)
    q,r=raw(x['i'],p0,p1);T=' '.join(r);n=max(1,len(r))
    ln=sorted(len(norm(l)) for l in r);med=ln[n//2]
    w=re.findall(r'\w+',T)
    z=dict(x);z.pop('words',None)
    z.update(q=q,nl=n,med=med,near=sum(abs(a-med)<=.2*med for a in ln)/n,hy=sum(l.rstrip().endswith(('-','⸗','¬')) for l in r)/n,
      cap=sum(bool(re.match(r'\W*[A-ZÆ]',l)) for l in r)/n,ego=len(M1.findall(T))/max(1,len(w))*1000,dig=len(re.findall(r'\d|\b[ivxlc]{2,}\b',T))/max(1,len(w)),
      man=d.get('iiif_manifest'),na=d.get('notAfter'),nr=len(d['text'].split('\n')),
      a=' '.join(r[:6])[:260],b=' '.join(r[n//2:n//2+9])[:380])
    o.append(z)
json.dump(o,open('late_%d.json'%k,'w',encoding='utf8'),ensure_ascii=False)
print(k,len(o))
