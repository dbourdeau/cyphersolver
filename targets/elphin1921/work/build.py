"""Rebuild (this session): quad.bin from quadgrams.json; mono key file (both G.H.Q. layouts) and Playfair key file from a word list."""
import json,struct,sys
import wsolve
A='ABCDEFGHIJKLMNOPQRSTUVWXYZ';A25='ABCDEFGHIKLMNOPQRSTUVWXYZ'
D=json.load(open('quadgrams.json'));Q=D['q'];FL=D['floor']
with open('quad.bin','wb') as f:
    for a in A:
        for b in A:
            for c in A:
                f.write(struct.pack('26f',*[Q.get(a+b+c+d,FL) for d in A]))
words=[w.strip().upper() for w in open(sys.argv[1]) if w.strip()]
seen={};seenp={}
for w in words:
    for tag,fn in (('layout',wsolve.layout),('firstway',wsolve.firstway)):
        k=fn(w)
        if k and k not in seen: seen[k]=tag+':'+w
    sq=[]
    for c in w.replace('J','I'):
        if c in A25 and c not in sq: sq.append(c)
    if sq:
        s=''.join(sq+[c for c in A25 if c not in sq])
        if s not in seenp: seenp[s]=w
open('keys_mono.tsv','w').write(''.join(f'{k}\t{v}\n' for k,v in seen.items()))
open('keys_pf.tsv','w').write(''.join(f'{k}\t{v}\n' for k,v in seenp.items()))
print(len(words),len(seen),len(seenp))
