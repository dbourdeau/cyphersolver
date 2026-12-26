"""copy_final: copy A; at places of doubt or disagreement the arbiter's groups, sure only if he is sure and agrees with A or B"""
import sys,re,difflib
sys.path.insert(0,__file__.rsplit('/',1)[0])
from common import *
D=sys.argv[1]
A={**load(D+'/A1.txt'),**load(D+'/A2.txt')};B={**load(D+'/B1.txt'),**load(D+'/B2.txt')}
arb={int(p[0]):p for p in (l.rstrip('\n').split('\t') for l in open(D+'/ARBITRE.tsv',encoding='utf8')) if p[0].isdigit()}
pl={}
for l in open(D+'/LIEUX.tsv',encoding='utf8'):
    p=l.split('\t'); pl.setdefault(p[1],[]).append((int(p[0]),int(p[2]),int(p[3])))
kept=lost=0
out=['# final copy of the cipher groups; ? = doubtful, a hole; {} = words in clear on the page (long passages shortened)']
for c in A:
    a=groups(A[c]); b=groups(B[c]); a0=[x[:2] for x in a]; b0=[x[:2] for x in b]
    # B text for a place: map by opcodes
    ops=difflib.SequenceMatcher(None,a0,b0,autojunk=False).get_opcodes()
    def bpart(i,j):
        r=[]
        for op,i1,i2,k1,k2 in ops:
            if op=='equal': r+=[b0[k1+x-i1] for x in range(max(i,i1),min(j,i2))]
            elif (i1>=i and i2<=j) and (i1<j or i1==i): r+=b0[k1:k2]
        return r
    rep={}
    for n,i,j in pl.get(c,[]):
        p=arb[n]; g=[] if p[2].strip()=='-' else [x[:2] for x in p[2].split()]
        sure=p[3].startswith('s')
        if sure and g in (a0[i:j],bpart(i,j)): r=g; kept+=1
        else:
            base=g if g else a0[i:j]; r=[x+'?' for x in base]; lost+=1
        rep[i]=(j,r)
    s=[];n=0;skip=0
    line=[]
    def emit(i):
        if i in rep:
            j,r=rep[i]; line.extend(r); return j
        return None
    for k,t in A[c]:
        if k=='T': line.append('{'+t+'}'); continue
        if n<skip: n+=1; continue
        if n in rep:
            j,r=rep[n]; line.extend(r)
            if j>n: skip=j; n+=1; continue
        line.append(t[:2]); n+=1
    if n in rep and rep[n][0]==n: line.extend(rep[n][1])
    out.append(f'[{c}]')
    for i in range(0,len(line),24): out.append(' '.join(line[i:i+24]))
open(D+'/final.txt','w',encoding='utf8').write('\n'.join(out)+'\n')
print('places settled',kept,'left as holes',lost)
for c,s in load(D+'/final.txt').items():
    g=groups(s); print(c,len(g),'doubtful',sum(x.endswith('?') for x in g))
