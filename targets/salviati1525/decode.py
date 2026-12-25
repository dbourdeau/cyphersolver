#!/usr/bin/env python3
"""Mechanical decode of the neutral-label transcription. usage: decode.py key.tsv f55r.txt ...
(clear text) stays in brackets, <x> = sign without value, null signs are dropped, ~x = damaged sign."""
import re,sys
def key(p):
    k={}
    for l in open(p,encoding='utf8').read().splitlines()[1:]:
        s,v=l.split('\t')[:2]; k[s]='' if v=='-' else v
    return k
def items(line):
    for t in re.findall(r'\([^)]*\)|<hole>|\S+',line): yield t
def dec(line,k):
    out=[]
    for t in items(line):
        if t[0]=='(' : out.append(t)
        elif t=='<hole>': out.append('[...]')
        else:
            v=k.get(t.lstrip('~'))
            if v is None: out.append('<%s>'%t)
            elif v: out.append(v.replace(' ','_'))
    return ' '.join(out)
if __name__=='__main__':
    k=key(sys.argv[1])
    for f in sys.argv[2:]:
        print('##',f.split('/')[-1])
        for l in open(f,encoding='utf8').read().splitlines():
            n,x=l.split('\t'); print(n,dec(x,k))
