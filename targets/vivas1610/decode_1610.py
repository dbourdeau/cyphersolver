"""Output of key.tsv (the tested table, nothing added) on the four letters of 1610: transcriptions/V*_key_output.txt.
    python decode_1610.py [--check]
<g> = a group without a value, ? = lost in the gutter, as in the transcription."""
import csv,sys
from pathlib import Path
H=Path(__file__).resolve().parent
K={r['group']:r['value'] for r in csv.DictReader(open(H/'key.tsv',encoding='utf-8'),delimiter='\t')}
bad=0
for n in ('V5','V6','V7','V8'):
    out=[]
    for l in open(H/f'transcriptions/{n}_cipher.txt',encoding='utf-8'):
        out.append(' '.join(t if t in ('/','?') else K.get(t,f'<{t}>') for t in l.split()))
    x='\n'.join(out)+'\n'; p=H/f'transcriptions/{n}_key_output.txt'
    g=[t for o in out for t in o.split()]; print(n,'groups without a value',sum(t[0]=='<' for t in g))
    if '--check' in sys.argv: bad+=p.read_bytes()!=x.encode()
    else: p.write_bytes(x.encode())
sys.exit(bad>0)
