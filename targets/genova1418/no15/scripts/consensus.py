"""Write reading_15.md: reader A's words with the lower of the two grades; where the two readers give different words for a code word both are shown (A / B)."""
import re,sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from count import *
o=['# AGS Estado 1418,15: reading by sense, consensus of two readers','Words of reader A; no mark = certain for both readers; {x} probable; ‹x› not read; § = code word without value in the key; § {x / y} = the readers differ; <...> = written in clear. Readers: reading/A, reading/B. Counts: COUNT.txt. Values given by the other dispatch (no. 14) are NOT entered here; see README.md.','']
for p,img in (('15-2',2),('15-3',3)):
    A=words(H/f'reading/A/{p}.txt'); B=words(H/f'reading/B/{p}.txt'); C=iter(cons(A,B)[0]); alt={}
    for op,i,j,k,l in difflib.SequenceMatcher(None,[x[2] for x in A],[x[2] for x in B],False).get_opcodes():
        if op=='replace' and j-i==l-k:
            for x in range(j-i): alt[i+x]=B[k+x]
    n=-1; o.append(f'## image {img} (held out, measured)\n')
    for l in open(H/f'reading/A/{p}.txt',encoding='utf-8'):
        a,b=l.rstrip('\n').split('\t',1); s=[]
        for part in re.split(r'(<[^>]*>)',b):
            if part.startswith('<'): s.append(part); continue
            for w in W.findall(part):
                n0=''.join(c for c in re.sub(r'[§{}\[\]‹›?.,;:/]','',w) if c.isalnum())
                if not n0 and '‹' not in w: s.append(w); continue
                n+=1; g=next(C)[0]
                if w.startswith('§') and n in alt and '‹' not in w: w='§{'+re.sub(r'[§{}]','',w)+' / '+alt[n][2]+'}'
                elif g=='P' and '{' not in w: w='{'+w+'}'
                s.append(w)
        o.append(a+' '+' '.join(s))
    assert next(C,None) is None; o.append('')
q=H/'reading_15.md'; assert not q.exists(); q.write_text('\n'.join(o),encoding='utf-8')
