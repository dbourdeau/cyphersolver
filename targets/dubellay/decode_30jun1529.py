"""Decode BnF fr. 3040 ff. 68-69 (du Bellay to Montmorency, 30 June 1529) with texts/30jun1529_signs.tsv."""
import re, os
D=os.path.dirname(os.path.abspath(__file__))
key={}
for l in open(os.path.join(D,'texts','30jun1529_signs.tsv'),encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    p=l.rstrip('\n').split('\t'); key[p[0]]=p[1]
n=ok=lost=doubt=unk=0; bad=[]
for l in open(os.path.join(D,'texts','30jun1529_transcription.txt'),encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    lab,rest=l.rstrip('\n').split(' ',1); out=''
    for t in re.findall(r'\[[^\]]*\]|\S+',rest):
        if t[0]=='[': out+=' '+t[1:-1].upper()+' '; continue
        if t=='|': out+=' '; continue
        if t.endswith('^'):
            lost+=1; t=t[:-1]
        q='?' in t; b=t.replace('?',''); n+=1; doubt+=q
        if b not in key: bad.append((lab,t)); continue
        v=key[b]
        if v.startswith('{'): unk+=1
        out+=(' '+v+' ') if len(v)>2 else v
    print(lab, re.sub(' +',' ',out).strip())
print(f'\nsigns {n}, doubtful {doubt}, unidentified {unk}, of these taken from the copy {lost}; labels not in table: {bad}')
