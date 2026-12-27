"""usage: grade2.py words2.txt consensus.tsv P1|P2 : cuts the decoded consensus of the blind copies into the listed words, in order, and grades each.
S: all groups of the word kept (copies A2 and B2 agree). M: at least one group settled by the third copy, none open.
H: a group is open, or the value of the table does not fit the sentence (marked ! in the list). Nulls go with the word before them."""
import re,sys,pathlib
here=pathlib.Path(__file__).resolve().parent
kf=next(p for p in (here/'frozen2/key_batz.tsv',here.parent/'frozen/key_batz.tsv',here/'../frozen/key_batz.tsv') if p.exists())
K={l.split('\t')[0]:l.split('\t')[2] for l in open(kf,encoding='utf8').read().splitlines()[1:]}
G=[x for l in open(sys.argv[2],encoding='utf8') if l.startswith(sys.argv[3]) and '\t' in l for x in re.findall(r'\{[^}]*\}|\S+',l.split('\t',1)[1]) if x[0]!='{']
val=lambda x: x if x[0]=='<' else K[x.strip('+')]
i=0; out=[]
while val(G[i])=='': i+=1
for l in open(sys.argv[1],encoding='utf8').read().splitlines():
    if not l or l[0]=='#': continue
    m=re.split(r'\|(?![^<]*>)',l); w,v=m[0],m[1].replace('+',''); bad=len(m)>2; s='';g=[]
    while s!=v:
        if i>=len(G) or not v.startswith(s): sys.exit(f'mismatch at {w}: {s!r} / {v!r} {G[i:i+8]}')
        s+=val(G[i]); g.append(G[i]); i+=1
    while i<len(G) and val(G[i])=='': g.append(G[i]); i+=1
    out.append(('H' if bad or any(x[0]=='<' for x in g) else 'M' if any(x.endswith('+') for x in g) else 'S',w,m[1],' '.join(g),m[2].strip('! ') if bad else ''))
if i<len(G): sys.exit(f'left over {G[i:i+9]}')
print('grade\tword\tvalue of the table\tgroups\tproposal')
for o in out: print('\t'.join(o))
c={k:sum(o[0]==k for o in out) for k in 'SMH'}; t=len(out)
print(f"# words {t}: S {c['S']} ({c['S']/t:.1%}), M {c['M']}, H {c['H']}; read S+M {(c['S']+c['M'])/t:.1%}")
