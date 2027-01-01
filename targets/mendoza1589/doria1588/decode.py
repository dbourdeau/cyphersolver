"""Letter EST,LEG,1420,213 in Cg.13: applies ../key_cg13_partial.tsv and key_additions.tsv to transcription.txt and counts the words of reading.md.
Usage: python decode.py [--check]   writes words.tsv and decryption.txt, the key over the signs, line by line (--check: compares only). Words in [..] in reading.md are holes."""
import re,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
K={}
for l in (HERE.parent/'key_cg13_partial.tsv').read_text(encoding='utf-8').splitlines():
    p=l.split('\t')
    if not l.startswith('#') and len(p)>2 and p[2].strip()!='*': K[p[0].strip()]=p[1].split(' ')[0]   # a proposal (*) is not used
ADD={p[0]:p[1:] for p in (l.split('\t') for l in (HERE/'key_additions.tsv').read_text(encoding='utf-8').splitlines()[1:])}
K['g']='e';K['dur']='porque'
for k,v in ADD.items():
    if k not in K or k in('dun','tum','cor'): K[k]=v[0]
def value(s):
    b=s.rstrip(":.+'^=~");m=s[len(b):]
    if b not in K: return None
    v=K[b]
    if b.isalpha() and len(b)>1: return v+('s' if '.' in m else '')
    if "'" in m: v=v[0]+'r'+v[1:]
    if '~' in m: v=v[0]+v
    for c,x in ((':','n'),('.','s'),('+','r'),('=','l')):
        if c in m: v+=x
    return v
norm=lambda t:re.sub('[^a-z]','',t.lower().replace('y','i').replace('j','i'))
def run():
    signs=[]
    for l in (HERE/'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0]!='#': signs+=re.sub(r'\[[^\]]*\]',' ',l.split(' ',1)[1]).split()
    text=' '.join(l.split(' ',1)[1] for l in (HERE/'reading.md').read_text(encoding='utf-8').splitlines() if re.match(r'\d ',l))
    words=[(a or b,bool(a)) for a,b in re.findall(r'\[(\w+)[^\]]*\]|(\w+)',re.sub(r'\{[^}]*\}',' ',text))]
    out=[];i=0
    for t,h in words:
        m=norm(t);s='';k=i
        while k<len(signs) and len(s)<len(m): s+=norm(value(signs[k]) or '?');k+=1
        out.append((t,' '.join(signs[i:k]),'hole' if h else 'sure' if s==m else 'DIFFERS: '+s));i=k
    return out,len(signs)-i
def plain():
    o=['# EST,LEG,1420,213: output of the key over transcription.txt, sign by sign, nothing corrected. [..] = in clear; ? = no value.']
    for l in (HERE/'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and l[0]!='#':
            a,b=l.split(' ',1);o.append(a+'\t'+' '.join(x if x[0]=='[' else value(x) or '?' for x in re.findall(r'\[[^\]]*\]|\S+',b)))
    return '\n'.join(o)+'\n'
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8');o,left=run();t='word\tsigns\tclass\n'+''.join('\t'.join(x)+'\n' for x in o);p=HERE/'words.tsv'
    d=HERE/'decryption.txt'
    if '--check' in sys.argv: ok=p.read_text(encoding='utf-8')==t and d.read_text(encoding='utf-8')==plain();print('same' if ok else 'FILES DIFFER')
    else: p.write_text(t,encoding='utf-8',newline='\n');d.write_text(plain(),encoding='utf-8',newline='\n')
    n=sum(x[2]=='sure' for x in o);print(f'{n} of {len(o)} cipher words ({n/len(o):.1%}); signs left: {left}');print([x for x in o if x[2].startswith('D')])
