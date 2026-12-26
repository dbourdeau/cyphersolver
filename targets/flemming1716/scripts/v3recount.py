"""v3recount.py: for every reading of targets/flemming1716 (folder readings and the two new ones), list the hole words that
key v3 (key v2 + 11 null, 19 b, 92 w) would read, i.e. every bracket of the word is explained by the v3 value of its groups.
Run from targets/flemming1716/. Uses the bracket-to-group mapping of brackets.py."""
import re,sys,csv
from pathlib import Path
sys.path.insert(0,'scripts'); import check_reading as C, decode as D
k2=D.load_key()
V3={11:('null',''),19:('letter','b'),92:('letter','w')}
def val(k,v):
    if v in V3: return V3[v][1]
    kind,x=k2[v]; return '<%s>'%x if kind=='code' else x
def groups_of(doc):
    runs={}
    for r in csv.DictReader(open(f'transcription/{doc}_settled.tsv',encoding='utf-8'),delimiter='\t'):
        seq=[]
        for kd,v in D.tokens(r['numbers']):
            if kd=='DOUBT': s2=s3='[?%s]'%v
            elif kd=='X': s2=s3='[%s]'%v
            elif v in k2:
                kind,x=k2[v]; s2='<%s>'%x if kind=='code' else x; s3=val(k2,v)
            else: s2=s3='[%d]'%v
            seq.append((C.dnorm(s2),C.dnorm(s3).replace('w','u')))
        runs.setdefault(r['run_no'],[]).extend(seq)
    return runs
tot=0
for p in sorted(Path('reading').glob('*.md')):
    doc=p.stem; G=groups_of(doc); n=0
    for line in p.read_text(encoding='utf-8').splitlines():
        m=re.match(r'^(\d+(?:\+\d+)*)\.\s',line)
        if not m: continue
        rns=m.group(1).split('+'); cipher=' '.join(re.findall(r'⟦([^⟧]*)⟧',line))
        seq=[x for r in rns for x in G[r]]; target=''.join(a for a,b in seq)
        offs=[];pos=0
        for a,b in seq: offs.append((pos,pos+len(a),b)); pos+=len(a)
        for tok in re.findall(r'\S+',cipher):
            parts=re.findall(r'\[[^\]]*\]|[^\[\]]+',tok)
            if not any(x.startswith('[') for x in parts): continue
            pat=''.join('(.*?)' if x.startswith('[') else (re.escape(C.norm(x)) if x.strip('.,;:!?()«»"\'') not in C.CODES else '(?:%s|%s)'%(re.escape('<%s>'%C.CODES[x.strip('.,;:!?()«»"\'')]),re.escape(C.norm(x)))) for x in parts)
            # locate this word in the run's target by matching the whole line pattern
            fullpat=C.pattern(cipher)
        # word-level: rebuild with capture groups over the whole line
        pat=[];labels=[]
        for wi,tok in enumerate(re.findall(r'\S+',cipher)):
            for x in re.findall(r'\[[^\]]*\]|[^\[\]]+',tok):
                if x.startswith('['): pat.append('(.*?)'); labels.append((wi,tok,x[1:-1]))
                elif x.strip('.,;:!?()«»"\'') in C.CODES:
                    q=x.strip('.,;:!?()«»"\''); pat.append('(?:%s|%s)'%(re.escape('<%s>'%C.CODES[q]),re.escape(C.norm(x))))
                else: pat.append(re.escape(C.norm(x)))
        mm=re.fullmatch(''.join(pat),target,flags=re.S)
        if not mm: print('#nomatch',doc,m.group(1)); continue
        ok={}
        for i,(wi,tok,sup) in enumerate(labels,1):
            a,b=mm.span(i)
            v3=''.join(bb for (x,y,bb) in offs if x>=a and y<=b) if a<b else ''
            covered=all((x>=a and y<=b) or y<=a or x>=b for (x,y,bb) in offs)
            want='' if sup=='.' else C.norm(sup)
            good=covered and a<b and v3==want and not v3.startswith('[') and '[' not in v3
            ok.setdefault(wi,[]).append(good)
        for wi,v in ok.items():
            if all(v):
                tok=re.findall(r'\S+',cipher)[wi]; n+=1; print(doc,m.group(1),tok)
    tot+=n
print('words that key v3 would read:',tot)
