import sys,collections,re
sys.path.insert(0,__import__('os').path.dirname(__file__))
from outil import norm
# Table v3 syllabique (PREREG-L0127) : valeurs = mot | 'pref-' | '-suff' | '-inf-' | multi-mots | '<nul>'
# témoin : code sans '?' ; valeur sans '?' ; '<nul>' admis, autres '<...>' exclus ; confiance HIGH ou MED (LOW ignoré)
# candidates : >=1 HIGH ou (>=2 MED venant d'>=2 lettres) ; majorité stricte (poids H+M) sinon code exclu ;
# puis RÈGLE H : la valeur gagnante doit avoir >=1 témoin HIGH (sinon code exclu)
def canon(v):
    v=v.strip()
    if v.lower()=='<nul>': return '<nul>'
    if not v or v.startswith('<') or '?' in v: return None
    l=v.startswith('-'); r=v.endswith('-'); core=v.strip('-')
    ws=[norm(w) for w in core.split()]; ws=[w for w in ws if w]
    if not ws: return None
    if len(ws)>1 and (l or r): return None
    return ('-' if l else '')+' '.join(ws)+('-' if r else '')
if __name__=='__main__':
    out=sys.argv[1]; H=collections.defaultdict(collections.Counter); M=collections.defaultdict(collections.Counter); ML=collections.defaultdict(lambda: collections.defaultdict(set))
    for a in sys.argv[2:]:
        let=a.split('/')[-1].split('-align')[0]
        assert 'L0127' not in let, 'lettre tenue à l écart interdite'
        for line in open(a,encoding='utf-8'):
            p=line.rstrip('\n').split('\t')
            if len(p)<6 or p[0]=='pos': continue
            code,val,conf=p[3].strip(),p[4],p[5].strip().upper()
            if not code or code.endswith('?') or not re.match(r'^\d+',code): continue
            v=canon(val)
            if v is None: continue
            if conf=='HIGH': H[code][v]+=1
            elif conf=='MED': M[code][v]+=1; ML[code][v].add(let)
    n=0
    with open(out,'w',encoding='utf-8') as f:
        f.write('code\tvaleur\tn\tregle\tH\tM\n')
        for code in sorted(set(H)|set(M),key=lambda c:(int(re.match(r'\d+',c).group()),c)):
            ok={v:H[code][v]+M[code][v] for v in set(H[code])|set(M[code]) if H[code][v]>=1 or (M[code][v]>=2 and len(ML[code][v])>=2)}
            if not ok: continue
            tot=sum(H[code].values())+sum(M[code].values())
            best=max(ok,key=ok.get)
            if sorted(ok.values())[-2:-1]==[ok[best]]: continue
            if ok[best]*2<=tot: continue
            if H[code][best]<1: continue
            f.write('%s\t%s\t%d\t%s\t%d\t%d\n'%(code,best,ok[best],'H' if H[code][best] else 'M2',H[code][best],M[code][best])); n+=1
    print('entrées',n)
