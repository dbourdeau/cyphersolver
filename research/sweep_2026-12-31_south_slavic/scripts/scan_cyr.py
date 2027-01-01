#!/usr/bin/env python3
"""scan_cyr.py TEXT...: decode every OCR token by simple litorea, 'Greek' numeral reversal, both reversed, and plain
reversal, and list tokens whose decode is a known word while the token itself is not. Control: 20 random involutions."""
import sys,re,random,collections
T=[(f,re.sub(r'[-=\u00ad]\s*\n\s*','',open(f,encoding='utf8',errors='replace').read())) for f in sys.argv[1:]]
N=str.maketrans({'ѣ':'е','Ѣ':'е','ъ':'','ь':'','ѳ':'ф','і':'и','ї':'и','й':'и','ѡ':'о','ы':'и','ѕ':'з','ѧ':'а','ѫ':'у','є':'е','ё':'е','ј':'и','ѵ':'и','8':'у','$':'у','%':'е'})
def n(w): return w.lower().translate(N)
raw=re.compile(r"[А-Яа-яЀ-ӿ8$%]{4,}")
W=collections.Counter(n(w) for _,t in T for w in raw.findall(t))
D={w for w,c in W.items() if c>=6 and len(w)>=5}
lit=dict(zip('бвгджзклмн','щшчцхфтсрп')); lit.update({v:k for k,v in lit.items()})
gr=dict([('а','ф'),('ф','а'),('д','з'),('в','и'),('и','в'),('г','з'),('з','г'),('к','п'),('п','к'),('л','о'),('о','л'),('р','ц'),('ц','р'),('у','х'),('х','у'),('е','е'),('н','н')])
gr2=dict(gr); gr2.update({'е':'н','н':'е'})
def ap(k): return lambda w:''.join(k.get(c,c) for c in w)
S={'litorea':ap(lit),'greek':ap(gr),'greek e/n':ap(gr2),'reversed':lambda w:w[::-1],'greek rev':lambda w:ap(gr2)(w)[::-1],'litorea rev':lambda w:ap(lit)(w)[::-1]}
def hits(f):
    return {w:f(w) for w in W if len(w)>=5 and w not in D and W[w]<=3 and f(w) in D and f(w)!=w}
for s,f in S.items():
    h=hits(f); print('##',s,len(h),' '.join(f'{a}>{b}' for a,b in list(h.items())[:60]))
al=list('абвгдежзиклмнопрстуфхцчшщ'); r=random.Random(1); c=[]
for _ in range(20):
    p=al[:]; r.shuffle(p); k={}
    for a,b in zip(p[::2],p[1::2]): k[a]=b;k[b]=a
    c.append(len(hits(ap(k))))
print('control random involutions',sorted(c), 'words',len(W),'dict',len(D))
