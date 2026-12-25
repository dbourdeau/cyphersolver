import re,pathlib,difflib
H=pathlib.Path(__file__).resolve().parent
t=(H/'LECTURE.md').read_text()
for s in t.split('\n## ')[1:]:
    h,b=s.split('\n',1); b=re.sub(r'<[^>]*>','',b); w=[x for x in b.split() if x!='/']
    p=sum('{' in x for x in w); r=sum(x[0]=='[' for x in w); n=sum('‹' in x for x in w); k=len(w)
    print(h,'| mots',k,'sûrs',k-p-r-n,f'{(k-p-r-n)/k:.1%}','probables',p,'restitués',r,'non lus',n)
import re
def rd(f): return [(l.split('\t')[0],[x.replace('?','') for x in re.sub(r'<[^>]*>','',l.rstrip('\n').split('\t')[1]).split() if x!='?']) for l in open(H/f)][1:]
for a,b in(('copie-A/218-p1.txt','copie-B/218-p1-bis.txt'),('copie-A/220-p1.txt','copie-B/220.txt')):
    A=[t for _,x in rd(a) for t in x];B=[t for _,x in rd(b) for t in x]
    e=sum(j.size for j in difflib.SequenceMatcher(None,A,B,False).get_matching_blocks()); print(a,b,len(A),len(B),'accord brut',f'{2*e/(len(A)+len(B)):.1%}')
