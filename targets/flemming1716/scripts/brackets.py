"""List every marked departure of the readings of targets/flemming1716 with the groups under it.
Run from targets/flemming1716/. For each bracket: doc, run, key letters (what key v2 gives), supplied text, groups."""
import re,sys,csv
from pathlib import Path
sys.path.insert(0,'scripts'); import check_reading as C, decode as D
key=D.load_key()
def groups_of(doc):
    runs={}
    for r in csv.DictReader(open(f'transcription/{doc}_settled.tsv',encoding='utf-8'),delimiter='\t'):
        seq=[]
        for k,v in D.tokens(r['numbers']):
            if k=='DOUBT': s='[?%s]'%v
            elif k=='X': s='[%s]'%v
            elif v in key:
                kind,val=key[v]; s='<%s>'%val if kind=='code' else val
            else: s='[%d]'%v
            g=('{%s}'%v) if k=='DOUBT' else str(v)
            seq.append((g,C.dnorm(s)))
        runs.setdefault(r['run_no'],[]).extend(seq)
    return runs
out=csv.writer(sys.stdout,delimiter='\t'); out.writerow(['doc','run','word','key_gives','supplied','groups'])
for p in sorted(Path('reading').glob('*.md')):
    doc=p.stem; dec=C.decryption(doc); G=groups_of(doc)
    for line in p.read_text(encoding='utf-8').splitlines():
        m=re.match(r'^(\d+(?:\+\d+)*)\.\s',line)
        if not m: continue
        rns=m.group(1).split('+'); cipher=' '.join(re.findall(r'⟦([^⟧]*)⟧',line))
        seq=[x for r in rns for x in G[r]]; target=''.join(s for g,s in seq)
        # build pattern with capture groups for brackets
        pat=[];labels=[]
        for tok in re.findall(r'\S+',cipher):
            for part in re.findall(r'\[[^\]]*\]|[^\[\]]+',tok):
                if part.startswith('['): pat.append('(.*?)'); labels.append((tok,part[1:-1]))
                elif part.strip('.,;:!?()«»"\'') in C.CODES:
                    q=part.strip('.,;:!?()«»"\''); pat.append('(?:%s|%s)'%(re.escape('<%s>'%C.CODES[q]),re.escape(C.norm(part))))
                else: pat.append(re.escape(C.norm(part)))
        mm=re.fullmatch(''.join(pat),target,flags=re.S)
        if not mm: print('#nomatch',doc,m.group(1)); continue
        # map char offsets to groups
        offs=[];pos=0
        for g,s in seq: offs.append((pos,pos+len(s),g,s)); pos+=len(s)
        for i,(tok,sup) in enumerate(labels,1):
            a,b=mm.span(i)
            gs=[f'{g}={s or "-"}' for (x,y,g,s) in offs if (x<b and y>a) or (x==y==a and a==b and False)]
            if a==b:  # nothing given by key here: note neighbouring groups
                prev=[f'{g}={s}' for (x,y,g,s) in offs if y==a][-1:]
                gs=['after '+','.join(prev)] if prev else ['start']
            out.writerow([doc,m.group(1),tok,target[a:b],sup,' '.join(gs)])
