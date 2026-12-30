"""Developpe es_MX.dic/.aff (LibreOffice) + lexique du depot. usage: lexique.py dic aff lexdepot sortie"""
import sys,re,unicodedata,collections
dic,aff,dep,out=sys.argv[1:]
def norm(s):
    s=s.lower().replace('ñ','\x01')
    s=''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
    return s.replace('\x01','ñ')
enc='utf-8'
SF=collections.defaultdict(list);PF=collections.defaultdict(list)
for l in open(aff,encoding=enc,errors='replace'):
    p=l.split()
    if len(p)>=5 and p[0] in('SFX','PFX'):
        st='' if p[2]=='0' else p[2]; ad=p[3].split('/')[0]; ad='' if ad=='0' else ad
        try: rx=re.compile(p[4]+'$' if p[0]=='SFX' else '^'+p[4])
        except re.error: continue
        (SF if p[0]=='SFX' else PF)[p[1]].append((st,ad,rx))
W=set()
for l in open(dic,encoding=enc,errors='replace'):
    w=l.strip().split('\t')[0].split(' ')[0]
    if not w or w.isdigit(): continue
    b,_,f=w.partition('/')
    W.add(b)
    for c in f:
        for st,ad,rx in SF.get(c,()):
            if b.endswith(st) and rx.search(b): W.add(b[:len(b)-len(st)]+ad)
        for st,ad,rx in PF.get(c,()):
            if b.startswith(st) and rx.search(b): W.add(ad+b[len(st):])
N={norm(w) for w in W}|{norm(w.strip()) for w in open(dep,encoding='utf-8')}
N={w for w in N if re.fullmatch('[a-zñ]+',w)}
open(out,'w',encoding='utf-8').write('\n'.join(sorted(N))+'\n'); print(len(N))
