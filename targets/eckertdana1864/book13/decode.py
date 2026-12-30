"""The eight Boston telegrams of 1864 in the book "Dana" - 13: python decode.py [--check]
Values: ../work/key_nov1863.tsv. John counts as a hole (its value is inferred). Writes decryption.txt."""
import re,sys
from pathlib import Path
H=Path(__file__).resolve().parent
KEY={};SRC={}
for l in (H.parent/'work/key_nov1863.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    p=l.split('\t'); KEY[p[0].lower()]=p[1]; SRC[p[0].lower()]=p[2]
FORM={'berths':'berth','nugget-ed':'nugget','plainfields':'plainfield','sextons':'sexton','torchems':'torch','torch':'torch'}
WORD={'berths':"Watson's",'nugget-ed':'arrested','plainfields':'enemies','sextons':'movements','torchems':'telegrams','torch':'telegram'}
SOUND={'immedy':'immediately','doughnut':'do not','wilby':'will be','toby':'to be','tooth':'to the','putty':'put to','offu':'of you','wilsey':'will see','ewell':'you will','four':'for','asa':'as a'}
docs={};cur=None
for l in (H/'coded_texts.txt').read_text(encoding='utf-8').splitlines():
    m=re.match(r'=== (B13-\d) \| (.*) ===',l)
    if m: cur=m[1]; docs[cur]=[m[2],[]]; continue
    m=re.match(r'\d+: (.*)$',l)
    if m: docs[cur][1]+=re.sub(r'\s+#.*$','',m[1]).split()
out=[];tot=hol=0
for k,(h,T) in docs.items():
    n=o=0;s=[]
    for t in T:
        c=t.strip('.,;').lower(); b=FORM.get(c,c)
        if b in KEY:
            n+=1; v=WORD.get(c,KEY[b])
            if SRC[b]=='inferred': o+=1; v='['+v+']'
            s.append('**'+v+'**')
        else: s.append(SOUND.get(c,t))
    tot+=n;hol+=o; out.append(f'== {k} | {h} | code words {n}, holes {o}\n'+' '.join(s)+'\n'); print(k,n,'code words',o,'holes')
print('all',tot,'code words',hol,'holes')
x='\n'.join(out); f=H/'decryption.txt'
if '--check' in sys.argv: print('same' if f.read_text(encoding='utf-8')==x else 'DIFFERS')
else: f.write_text(x,encoding='utf-8',newline='\n')
