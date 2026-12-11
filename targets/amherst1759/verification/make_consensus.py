"""Consensus of the two blind transcriptions (blind_A, blind_B), made before any decoding of pages 410, 457, 458.
Agreed signs are kept; any disagreement or one-reader-only sign becomes '?' (kept as a position). Capital S -> s.
Doubt marks are dropped (x? -> x; x|y -> x). Word-group gaps ' / ' kept as '/'. Bracketed plain items dropped."""
import re,difflib,sys
def toks(path):
    out=[]
    for line in open(path):
        line=re.sub(r'\[[^\]]*\]',' ',line)
        for t in line.split():
            out.append(t if t=='/' else t.rstrip('?').split('|')[0].lower() or '?')
        out.append('\n')
    return out
for pg in ['p0409','p0410','p0457','p0458']:
    a=toks(f'blind_A/{pg}.txt'); b=toks(f'blind_B/{pg}.txt')
    sa=[t for t in a if t not in ('/','\n')]; sb=[t for t in b if t not in ('/','\n')]
    sm=difflib.SequenceMatcher(None,sa,sb,autojunk=False)
    cons=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': cons+=sa[i1:i2]
        else: cons+=['?']*max(i2-i1,j2-j1)
    # re-insert A's group and line structure
    out=[];k=0
    for t in a:
        if t in ('/','\n'): out.append(t)
        else:
            out.append(cons[k]); k+=1
    out+=cons[k:]
    s=' '.join(out).replace(' \n ','\n').replace(' \n','\n')
    open(f'freeze/consensus_{pg}.txt','w').write(s.strip()+'\n')
    print(pg,len(cons),cons.count('?'))
