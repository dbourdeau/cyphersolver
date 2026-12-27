"""diff_AB.py: word-level comparison of transcription A (cipher_A.tsv) and blind transcription 2, after the agreed
normalisation (b=6, 9=g; doubt marks and punctuation dropped). 232 lines are renumbered 232.04/05/07 -> 232.01/02/03."""
import os as _os; _os.chdir(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..'))
import re
def n(w): return re.sub(r'\(\?\)|\[[^\]]*\]|[,.=]','',w).replace('b','6').replace('9','g')
A={};B={}
for l in open('transcription/transcription_A.tsv',encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    i,c,p=l.rstrip('\n').split('\t'); A[i]=[n(w) for w in re.sub(r'\[[^\]]*\]',' ',c).split() if n(w)]
ren={'232.04':'232.01','232.05':'232.02','232.07':'232.03'}
for l in open('transcription/transcription_B.txt',encoding='utf8'):
    m=re.match(r'(\d{3}\.\d\d): (.*)',l)
    if m:
        i=ren.get(m[1],m[1]); B[i]=[n(w) for w in re.sub(r'\[[^\]]*\]',' ',m[2]).split() if n(w)]
tot=same=0
for i in A:
    a,b=A[i],B.get(i,[])
    if len(a)!=len(b): print(i,'COUNT',len(a),len(b),a,b); continue
    for x,y in zip(a,b):
        tot+=1; same+=x==y
        if x!=y: print(i,'A',x,'B',y)
print('words',tot,'identical',same, 'A words',sum(map(len,A.values())),'B words',sum(map(len,B.values())))
