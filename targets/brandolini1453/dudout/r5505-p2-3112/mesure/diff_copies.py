import re,difflib,os
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','copistes')
def rd(f):
    o={}
    for l in open(f'{D}/{f}',encoding='utf-8'):
        m=re.match(r'(L\d\d|S\d|M\d\d)\s+(.*)',l)
        if m:o[m[1]]=[re.sub('~\\?$','',x) for x in re.sub(r'\{[^}]*\}',' {} ',m[2]).split() if x not in('/','|')]
    return o
a,b=rd('copie_A.txt'),rd('copie_B.txt'); same=tot=0; out=[]
for n in sorted(set(a)|set(b)):
    x,y=a.get(n,[]),b.get(n,[]); s=difflib.SequenceMatcher(None,x,y,False)
    e=sum(k.size for k in s.get_matching_blocks()); same+=e; tot+=max(len(x),len(y))
    out.append(f'## {n}  A:{len(x)} B:{len(y)} same:{e}\nA {" ".join(x)}\nB {" ".join(y)}')
    for op,i,j,k,l in s.get_opcodes():
        if op!='equal': out.append(f'  after sign {i} of A [{" ".join(x[max(0,i-3):i])}]: A={" ".join(x[i:j]) or "-"}  B={" ".join(y[k:l]) or "-"}')
open(f'{D}/desaccords.txt','w').write('\n'.join(out)+'\n'); print('same',same,'of',tot,round(same/tot,3))
