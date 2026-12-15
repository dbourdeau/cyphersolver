import re,difflib,collections,sys
sys.path.insert(0,'.')
exec(open('cmp.py').read().split("A=load")[0])
A=load('transcr_A.txt');B=load('transcr_B.txt')
out=[];stats=collections.Counter()
for k in A:
    a=[t for t in A[k] if t!='¦'];b=[t for t in B.get(k,[]) if t!='¦']
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False);toks=[]
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': toks+=a[i1:i2];stats['agree']+=i2-i1
        else:
            n=max(i2-i1,j2-j1);toks+=['?']*n;stats['disagree']+=n
    if toks: out.append(f"{k[0]}|{k[1]}|"+' '.join(toks))
open('prereg/transcription_consensus.txt','w').write('# Consensus of two blind transcriptions (A,B); disagreements = ? (holes). Numeric groups and signs only; clear text omitted.\n'+'\n'.join(out)+'\n')
print(stats)
