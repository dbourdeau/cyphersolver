# solver runs on codgraec288_transcription.tsv; start in the folder that holds g4.npy and corp.npy (made by c288_build_model.py)
# c288_run.py <variant> <seed>   variants: base, one( = '(ψ' one sign), SA (S and A one sign), ou (S written as two signs ο υ), noL1, nul (S and A left out), Snul, Anul, oA (οA one sign); sh, shSA, shnul = shuffled copies
import os,sys
H=os.path.dirname(os.path.abspath(__file__)); exec(open(H+'/c288_sol.py',encoding='utf8').read())
v,sd=sys.argv[1],int(sys.argv[2]); T=[];cur=None
for l in open(H+'/../codgraec288_transcription.tsv',encoding='utf8'):
    if l[0]=='#': continue
    ln,x,s=l.rstrip('\n').split('\t')[:3]
    if ln!=cur: T.append([]);cur=ln
    if s in('+','|','mark'): continue
    if s=='[blot]': T.append([]) if T[-1] else None; continue
    T[-1].append(s.rstrip('~'))
if v=='noL1': T=T[1:]
if v=='one': T=[[c for i,c in enumerate(l) if not(c=='ψ' and i and l[i-1]=='(')] for l in T]
if v=='SA': T=[['S' if c=='A' else c for c in l] for l in T]
if v=='ou': T=[[d for c in l for d in (('ο','υ') if c=='S' else (c,))] for l in T]
if v in('nul','shnul'): T=[[c for c in l if c not in 'SA'] for l in T]     # S/A as word divider or null
if v=='Snul': T=[[c for c in l if c!='S'] for l in T]
if v=='Anul': T=[[c for c in l if c!='A'] for l in T]
if v=='oA':
    U=[]
    for l in T:
        u=[]
        for c in l:
            if c=='A' and u and u[-1]=='ο': u[-1]='οA'
            else: u.append(c)
        U.append(u)
    T=U
if v=='shSA': T=[['S' if c=='A' else c for c in l] for l in T]
if v[:2]=='sh':
    f=[c for l in T for c in l]; random.Random(sd).shuffle(f); U=[]
    for l in T: U.append(f[:len(l)]); f=f[len(l):]
    T=U
T=[l for l in T if len(l)>3]
r=solve(T,seed=sd,rest=5); print(v,sd,sum(map(len,T)),len({c for l in T for c in l}),'%.3f'%r[0],r[1] if v[:2]!='sh' else '')
