"""Output of key.tsv on the two transcriptions: key_output_<date>.txt.    python decode.py [--check]
<x> = a sign without a value. Numbers above 282 are left as <n>: they probably have no meaning. [..] = lost in the binding."""
import csv,sys
from pathlib import Path
H=Path(__file__).resolve().parent
K={r[0]:r[1] for r in csv.reader(open(H/'key.tsv',encoding='utf-8'),delimiter='\t') if r and r[0][0]!='#'}
bad=0
for d in ('1676-07-01','1676-10-22'):
    out=[];n=u=0;kinds=set()
    for l in open(H/f'transcription_{d}.txt',encoding='utf-8'):
        l=l.strip()
        if not l or l[0]=='#': continue
        if l[0]=='@': out.append(l); continue
        if l.startswith('claro:'): out.append('{'+l[6:].strip()+'}'); continue
        o=[]
        for s in l.split():
            if s=='[..]': o.append(s); continue
            n+=1; kinds.add(s.rstrip('?')); v=K.get(s.rstrip('?'))
            if v is None: u+=1; o.append(f'<{s}>')
            elif v!='-': o.append(v)
        out.append(' '.join(o))
    x='\n'.join(out)+'\n'; p=H/f'key_output_{d}.txt'
    print(d,'signs',n,'kinds',len(kinds),'without a value',u)
    if '--check' in sys.argv: bad+=p.read_bytes()!=x.encode()
    else: p.write_bytes(x.encode())
sys.exit(bad>0)
