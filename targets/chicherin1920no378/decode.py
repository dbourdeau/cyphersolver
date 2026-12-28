"""Apply key.json to transcription.txt and write decryption.txt (unedited key output, rows of 25; . = a lost letter).
    python decode.py            write decryption.txt
    python decode.py --check    compare with it"""
import json,pathlib,sys
D=pathlib.Path(__file__).resolve().parent
K=json.loads((D/'key.json').read_text(encoding='utf8')); W,N=K['width'],K['cells']
G=' '.join(l for l in (D/'transcription.txt').read_text(encoding='utf8').splitlines() if not l.startswith('#')).split()
s=''
for i,g in enumerate(G,1):
    s+=(g[:5] if len(g)==6 else g+'.' if len(g)==4 else g)
    if i==K['lost_groups']['after_group']: s+='.'*K['lost_groups']['letters']
assert len(s)==645, len(s)
s=s[:N]; rows=-(-N//W); full=N%W; cols={}; p=0
for c in K['columns_in_sending_order_zero_based']:
    h=rows if c<full else rows-1; cols[c]=s[p:p+h]; p+=h
t=''.join(cols[c][r] for r in range(rows) for c in range(W) if r<len(cols[c]))
out='# Output of the key, not corrected. . = a lost letter.\n'+'\n'.join(t[i:i+W] for i in range(0,N,W))+'\n'
f=D/'decryption.txt'
if '--check' in sys.argv:
    ok=f.read_text(encoding='utf8')==out; print('same' if ok else 'DIFFERS'); sys.exit(not ok)
f.write_text(out,encoding='utf8',newline='\n')
