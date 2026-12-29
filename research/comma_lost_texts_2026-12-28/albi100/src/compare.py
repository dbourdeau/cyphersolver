"""Compare the transcription with the CoMMA machine text: every machine line should find its verse, in order. args: machine.txt text.txt"""
import re,sys,difflib
from m import norm
raw=[l for l in open(sys.argv[1],encoding='utf8').read().split('\n')[17:582]]
V=[(m[1],m[2]) for m in re.finditer(r'(?m)^ *(S?\d+) (.+)$',open(sys.argv[2],encoding='utf8').read())]
N=[norm(v) for _,v in V];best={}
for k,l in enumerate(raw):
    a=norm(l)
    if len(a)<12: continue
    s,j=max((difflib.SequenceMatcher(None,a,n,False).ratio(),j) for j,n in enumerate(N))
    if s>.5 and s>best.get(j,(0,))[0]: best[j]=(s,k,l)
    if s<=.5: print('machine line without verse:',k+17,l)
print('verses matched',len(best),'of',len(V),'mean similarity %.2f'%(sum(b[0] for b in best.values())/len(best)))
print('verses with no machine line:',[V[j] for j in range(len(V)) if j not in best])
print('low:',[(V[j][0],V[j][1],best[j][2],round(best[j][0],2)) for j in sorted(best) if best[j][0]<.72])
