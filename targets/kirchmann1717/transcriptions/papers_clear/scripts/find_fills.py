import re,unicodedata,difflib,sys
from pathlib import Path
R=Path(__file__).resolve().parent.parent
def n(w):
    w=''.join(c for c in unicodedata.normalize('NFD',w.lower()) if unicodedata.category(c)!='Mn')
    return re.sub('[^a-z0-9]','',w).replace('v','u').replace('j','i').replace('y','i')
def ptoks(ps):
    t=[]
    for p in ps:
        for l in open(R/f'settled/{p}.tsv',encoding='utf-8'):
            f=l.rstrip('\n').split('\t')
            if f[1]=='0': continue
            for k,w in enumerate(re.sub(r'\[del:[^\]]*\]','',f[2]).split()):
                if t and k==0 and re.search(r'\w[-_=]$',t[-1][0]): t[-1][0]=t[-1][0][:-1]+w; continue
                t.append([w,p,f[1]])
    return t
CL={}
for l in open(R/'work_t/c.txt',encoding='utf-8'):
    m=re.match(r'(0\d{3}[LR])\t(\d+)\t(.*)',l)
    if m: CL.setdefault(m[1],[]).append((m[2],re.findall(r'(<[^>]*>[a-z]*|\[\?\]|[^\s(]+)(?:\((fragment, )?([a-z-]+)\))?',m[3])))
def paper(pages):
    s=[]
    for p in pages:
        f=R/f'settled/{p}.tsv'; f=f if f.exists() else R/f'settled/{p}b.tsv'
        runs=iter(CL[p]) if p in CL else iter([]); prev=False
        for l in open(f,encoding='utf-8'):
            c=l.rstrip('\n').split('\t')
            if c[1]=='0':continue
            x=re.sub(r'\[del:[^\]]*\]','',c[2]).replace('# NB. #','#')
            for w in x.replace('#',' # ').split():
                if w=='#':
                    if not prev:
                        r,ws=next(runs)
                        for i,(a,fr,cl) in enumerate(ws): s.append([a,p,r,i,cl or 'read'])
                    prev=True
                else:
                    if re.search(r'\w',w): prev=False; s.append([w,p,'clear',0,'clear'])
    return s
PAP={'G5b':(['0081L','0081R'],['0081La','0081Ra']),'L8':(['0083R','0084L','0084R','0085L','0085R','0086L','0086R','0087L'],['0099R','0100L','0100R','0101L']),
'L67':(['0088R','0089L','0089R','0091R','0092L','0092R','0094L','0094R','0095L','0095R','0096L','0096R'],['0102R','0103L']),
'G2b':(['0053L'],['0054R']),'P41':(['0056R','0058L'],['0055L','0055R']),'L68':(['0068R','0069L','0069R'],['0066R','0067L','0067R'])}
if __name__=='__main__':
  for name,(pg,pp) in PAP.items():
    S=paper(pg);T=ptoks(pp); print('#####',name)
    a='';ia=[]; b='';ib=[]
    for i,w in enumerate(S):
        q=n(w[0]) ; a+=q; ia+=[i]*len(q)
    for i,w in enumerate(T): q=n(w[0]); b+=q; ib+=[i]*len(q)
    M={}
    for x,y,l in difflib.SequenceMatcher(a=a,b=b,autojunk=False).get_matching_blocks():
        for k in range(l): M[x+k]=y+k
    pos={}
    for k,i in enumerate(ia): pos.setdefault(i,[]).append(k)
    for i,w in enumerate(S):
        if w[4]!='hole': continue
        ks=pos.get(i,[]); m=[M[k] for k in ks if k in M]
        def near(d):
            j=i+d; 
            while 0<=j<len(S) and S[j][4]=='hole': j+=d
            if not 0<=j<len(S): return '-'
            mm=[M[k] for k in pos.get(j,[]) if k in M]; return (S[j][0], T[ib[mm[0 if d>0 else -1]]][0]+f'@{mm[0 if d>0 else -1]}' if len(mm)*2>=len(pos.get(j,[])) and mm else 'NOMATCH')
        tw=sorted(set(ib[y] for y in m)); 
        ok='OK ' if ks and len(m)==len(ks) and m==list(range(m[0],m[0]+len(m))) else '?? '
        l,r=near(-1),near(1)
        print(ok,w[1],w[2],w[3],w[0],'=>',' '.join(T[x][0] for x in tw),'|',T[tw[0]][1:] if tw else '', m[:1],m[-1:],'L',l,'R',r)
