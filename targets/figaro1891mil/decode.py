"""Apply key.tsv to words.tsv and compare words.tsv with the print. python decode.py [--check]. Standard library only."""
import csv,pathlib,re,sys
H=pathlib.Path(__file__).resolve().parent
rd=lambda f:list(csv.DictReader(open(H/f,encoding='utf8'),delimiter='\t'))
K={r['sign']:r['letter'] for r in rd('key.tsv')}; W=rd('words.tsv')
pr=re.sub(r'(?m)^#.*$','',(H/'transcription.txt').read_text(encoding='utf8'))
assert re.sub(r'\W','',pr)==''.join(r['signs'].replace(' ','') for r in W),'words.tsv is not the print'
holes=0
for r in W:
    raw=''.join(K[s] for s in r['signs'].split())
    assert raw==r['key gives']==re.sub(r'[\[\]]','',r['reading']),r
    holes+='[' in r['reading']
s='# Output of key.tsv. [ ] = the numbers had to be divided against the printed points.\n\n'+' '.join(r['reading'] for r in W)+'\n'
if '--check' in sys.argv: assert (H/'decryption.txt').read_text(encoding='utf8')==s; print(len(W),'words,',holes,'holes; decryption.txt same')
else: open(H/'decryption.txt','w',encoding='utf8',newline='\n').write(s)
