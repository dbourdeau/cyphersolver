"""Apply decode.py, unchanged, to transcription.txt. The clear words written among the numbers are kept in braces.
Scan 0194, second passage: the indicator is blotted and copied as "6?."; it is used as 6 (the only one of the 24 that gives Dutch).
Usage: python3 decrypt.py ../transcription.txt > ../decryption.txt"""
import re,sys
from decode import dec
n=None
for l in open(sys.argv[1],encoding='utf-8'):
    l=l.strip()
    if l.startswith('#'):
        m=re.search(r'scan (\d+)',l); print(('\n' if n else '')+'## scan '+m[1]); n=None; n=0; continue
    if not l: continue
    out=[]
    for part in re.split(r'(\{[^}]*\})',l):
        if part.startswith('{'): out.append(part); continue
        w=''
        for t in part.split()+['/']:
            m=re.fullmatch(r'(\d+)\??\.',t)
            if m: n=int(m[1]); out.append(f'<{n}>'); continue
            v=t.rstrip('?')
            if v=='/':
                if w: out.append(w); w=''
            elif 28<=int(v)<=99: w+=dec(int(v),n)
            else:
                if w: out.append(w); w=''
                out.append(f'[{v}]')
    print(' '.join(out))
