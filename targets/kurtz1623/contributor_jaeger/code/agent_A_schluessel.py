# liest daten/abschrift_1212_A.txt, schreibt daten/schluessel_A.tsv; --pruef zeigt Ausrichtung und Ausreisser
import re,sys
from collections import Counter,defaultdict
blocks=[];cur=None
for l in open('daten/abschrift_1212_A.txt'):
    if l.startswith('# 1212/'): nr=l.split()[1].split('/')[1]
    if l.startswith('KLAR:'): k=l[5:].strip()
    if l.startswith('CHIF:'): blocks.append((nr,k,l[5:].split()))
main=[b for b in blocks if not b[0].startswith('Z')]
vals=defaultdict(Counter);uns=Counter();wo=defaultdict(list)
for nr,k,t in main:
    for x in t:
        if x in '|/': continue
        v,i=x.split(':',1)
        if i=='??': uns['??']+=1; vals['??'][v]+=1; continue
        if i.endswith('?'): i=i[:-1]; uns[i]+=1
        vals[i][v]+=1; wo[i,v].append(nr)
with open('daten/schluessel_A.tsv','w') as f:
    f.write('ID\tKlartextwerte\tBelege\tdavon_unsicher\n')
    for i in sorted(vals,key=lambda i:(i=='??',-sum(vals[i].values()))):
        f.write(f"{i}\t{', '.join(f'{v}:{n}' for v,n in vals[i].most_common())}\t{sum(vals[i].values())}\t{uns[i]}\n")
if '--pruef' in sys.argv:
    for nr,k,t in blocks:
        w=''.join(' ' if x=='|' else '' if x=='/' else ('' if x[0]=='-' else x.split(':')[0]) for x in t)
        print(nr,'E:',k,'\n   C:',re.sub(' +',' ',w).strip())
    for i in vals:
        if len(vals[i])>1: print(i,dict(vals[i]),{v:wo[i,v] for v in vals[i] if vals[i][v]<3})
    h=defaultdict(Counter)
    for i in vals:
        for v,n in vals[i].items(): h[v][i]+=n
    for v in sorted(h): print(v,h[v].most_common())
    print(sum(sum(c.values()) for c in vals.values()),'Zeichen',len(vals),'IDs',sum(uns.values()),'unsicher')
