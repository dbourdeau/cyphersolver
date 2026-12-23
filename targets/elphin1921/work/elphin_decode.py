"""Independent rebuild (this session) of the Elphin decode: keyword ATHLONE in the G.H.Q. 9 Mar 1921 layout
(keyword then unused letters to 13, J omitted; the other 12 reversed beneath; 13th letter stands for itself).
Cipher text from ../transcription.txt; first and last three letters are dummies."""
import os,sys
A25='ABCDEFGHIKLMNOPQRSTUVWXYZ'
def layout(w):
    top=[]
    for c in w.upper().replace('J','I'):
        if c in A25 and c not in top: top.append(c)
    for c in A25:
        if len(top)==13: break
        if c not in top: top.append(c)
    bot=sorted([c for c in A25 if c not in top],reverse=True)
    k={c:c for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'}
    for t,b in zip(top[:12],bot): k[t]=b;k[b]=t
    return k,top,bot
T={}
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','transcription.txt'),encoding='utf-8'):
    if l[:2] in ('E1','E2'): a,b=l.split('\t');T[a]=b.replace(' ','').strip()
w=sys.argv[1] if len(sys.argv)>1 else 'ATHLONE'
k,top,bot=layout(w);print(w,' '.join(top),'/',' '.join(bot))
for n,c in T.items():
    print(n,len(c),c[:3].lower(),''.join(k[x] for x in c[3:-3]),c[-3:].lower(),'| dummies decode:',''.join(k[x] for x in c[:3]),''.join(k[x] for x in c[-3:]))
