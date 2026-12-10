import re,sys,difflib,collections
import os; C=os.environ.get('SANTACRUZ_DIR', '.') + '/'
sys.path.insert(0,C+'cryptanalysis/c01')
from decode import load_key,decode
K=load_key(C+'working/c13/SHEET1635_ours.tsv')
def parse(f):
    L={}
    for l in open(f):
        if l.startswith('#') or '\t' not in l: continue
        k,t=l.rstrip('\n').split('\t',1)
        t=re.sub(r'(CLEAR|CLAIR|GLOSE)\{[^}]*\}',' ',t)
        t=t.replace('?','')
        L[k.lstrip('0') if False else k]=t.split()
    return L
def norm(t,h2=False):
    base=re.split(r'\^',t)[0]
    base={'Uhook':'Uhook'}.get(base,base)
    return base
def toks(seq,h2):
    o=[];i=0
    s=[norm(t) for t in seq]
    if h2: s=['P' if x=='g' else x for x in s]
    while i<len(s):
        if s[i]=='R' and i+1<len(s) and s[i+1] in('e','a','o'): o.append('Z'+s[i+1]); i+=2
        else: o.append(s[i]); i+=1
    return o
for P in ('D156','D164'):
    a=parse(f'trans/{P}_pass1.txt'); b=parse(f'trans/{P}_pass2.txt')
    ka=[k.split('.')[0].lstrip('0')+'.'+k.split('.')[1].lstrip('0') for k in a]
    A=[t for k in a for t in a[k]]; B=[t for k in b for t in b[k]]
    sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
    print(P,len(A),len(B),'ratio',round(sm.ratio(),3))
    for h2 in (False,True):
        for nm,S in (('p1',A),('p2',B)):
            t=toks(S,h2); unk=sum(1 for x in t if x not in K)
            print(' h2g->P' if h2 else ' plain',nm,len(t),'unknown',unk)
    open(f'{P}_p1_dec.txt','w').write(' '.join(decode(toks(A,False),K,mark=False)))
    open(f'{P}_p2_dec.txt','w').write(' '.join(decode(toks(B,False),K,mark=False)))
    open(f'{P}_p1_decH2.txt','w').write(' '.join(decode(toks(A,True),K,mark=False)))
