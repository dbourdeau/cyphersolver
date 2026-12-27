"""Merged copy = tokens agreed by both passes + the arbiter's decision on each listed spot. Clear text from pass 1. Decodes nothing."""
import re,sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from diff import *
JOIN={'A04-013','A04-021','A04-025'}  # arbiter's report: this 5 stands tight against the 9 before it = one number, 95
for p in ('A02','A03','A04','A05','B02','C02','C03'):
    dec=dict(l.rstrip('\n').split('\t',1) for l in open(H/f'copies/arbitration/{p}-decisions.txt',encoding='utf-8') if '\t' in l)
    clear={l.split('\t')[0]:re.findall(r'<[^>]*>',l) for l in open(H/f'copies/pass1/{p}.txt',encoding='utf-8') if '\t' in l}
    s,n,eq=spots(p); k=0; o=[]
    for L,a,b,seg in s:
        out=[]
        for x in seg:
            if x[0]=='=': out+=x[1]; continue
            k+=1; i=f'{p}-{k:03d}'; v=dec.pop(i).strip(); v=[] if v=='(nothing)' else v.split()
            if i in JOIN:
                assert out[-1]=='9' and v[0].startswith('5'),(i,out[-3:],v); out[-1]='9'+v[0]; v=v[1:]
            out+=v
        c=iter(clear[L]); out=[next(c,'<...>') if t=='<>' else t for t in out]
        o.append(L+'\t'+' '.join(out))
    assert not dec,(p,dec)
    q=H/f'copies/final/{p}.txt'; assert not q.exists(); q.write_text('\n'.join(o)+'\n',encoding='utf-8'); print(p,len(o),'lines')
