"""Decode a sign-label transcription with texts/30jun1529_signs.tsv.
usage: python decode_signs.py [30jun1529 | 17oct1529]   (default 30jun1529)"""
import re, os, sys
NAME=sys.argv[1] if len(sys.argv)>1 else '30jun1529'
D=os.path.dirname(os.path.abspath(__file__))
key={}
for l in open(os.path.join(D,'texts','30jun1529_signs.tsv'),encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    p=l.rstrip('\n').split('\t'); key[p[0]]=p[1]
n=ok=lost=doubt=unk=0; bad=[]
for l in open(os.path.join(D,'texts',NAME+'_transcription.txt'),encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    lab,rest=l.rstrip('\n').split(' ',1); out=''
    for t in re.findall(r'\[[^\]]*\]|\S+',rest):
        if t[0]=='[': out+=' '+t+' '; continue
        if t=='|': out+=' '; continue
        if t.endswith('^'):
            lost+=1; t=t[:-1]
        q='?' in t; b=t.replace('?',''); n+=1; doubt+=q
        if b not in key: bad.append((lab,t)); continue
        v=key[b]
        if v.startswith('{'): unk+=1
        out+=' <'+v+'> ' if b.isupper() and len(b)>2 and v else v
    print(lab, re.sub(' +',' ',out).strip())
print(f'\nsigns {n}, doubtful {doubt}, unidentified {unk}, of these taken from the copy or cut at the margin {lost}; labels not in table: {bad}')
