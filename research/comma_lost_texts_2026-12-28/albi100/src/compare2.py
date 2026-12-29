"""Compare hilary/concordia transcriptions with the CoMMA machine text (albi100_full.txt), both ways, by 9-letter skeleton pieces."""
import re,sys,difflib
from m import norm
t=open('albi100_full.txt',encoding='utf8').read().split('\n')
S=''.join(re.sub(r'(?m)^ *(note|S?\d+)\b:?|gloss:|margin:','',open('%s/albi100_%s.txt'%(sys.argv[1],n),encoding='utf8').read().split('\n\n',3)[3]) for n in('hilary','concordia'))
S=norm(S)
low=[]
sm=difflib.SequenceMatcher(None,b='',autojunk=False)
tot=0;pos=0;import collections
for k in range(584,979):
    a=norm(t[k])
    if len(a)<10: continue
    w=S; best=0
    # locate by shared 5-grams, then ratio on that window
    c=collections.Counter()
    for i in range(len(a)-4):
        j=w.find(a[i:i+5])
        while j>=0: c[(j-i)//12]+=1; j=w.find(a[i:i+5],j+1)
    if c:
        for d,_ in c.most_common(3):
            seg=w[max(0,d*12-6):d*12+len(a)+18]
            m=sum(b.size for b in difflib.SequenceMatcher(None,a,seg,False).get_matching_blocks())/len(a); best=max(best,m)
    tot+=1
    if best<.75: low.append((k+1,round(best,2),t[k]))
print('machine lines',tot,'matched under .75:',len(low))
for l in low: print(*l)
