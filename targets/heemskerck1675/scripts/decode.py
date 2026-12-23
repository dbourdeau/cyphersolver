#!/usr/bin/env python3
"""Key of the Dutch envoys in Vienna, 1673-75: numbers 1-81 in alphabetical blocks. u = v."""
import re,sys
B='a1-7 b8-9 c10-11 d12-13 e14-20 f21-22 g23-24 h25-25 i26-32 k33-33 l34-36 m37-39 n40-44 o45-52 p53-55 q56-56 r57-60 s61-63 t64-66 u67-73 w74-75 x76-76 y77-80 x81-81'
K={}
for b in B.split():
    a,z=b[1:].split('-')
    for i in range(int(a),int(z)+1): K[i]=b[0]
def word(t): return ''.join(K.get(int(x.rstrip('?')),f'[{x}]')+('?' if x.endswith('?') else '') for x in t.split())
def text(s):
    out=[]
    for l in s.splitlines():
        if l.startswith('#') or not l.strip(): continue
        parts=re.split(r'(\{[^}]*\})',l);r=[]
        for p in parts:
            if p.startswith('{'): r.append(p)
            else: r+= [word(w) for w in p.split('/') if w.strip()]
        out.append(' '.join(r))
    return '\n'.join(out)
if __name__=='__main__': print(text(open(sys.argv[1],encoding='utf-8').read()))
