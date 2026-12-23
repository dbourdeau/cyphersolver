"""compare.py A B: align two cipher copies line by line, list every differing group. No key used."""
import sys,re,difflib
def load(f):
    d={}
    for l in open(f,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        lab=l.split()[0]; body=l[len(lab):]
        body=re.sub(r'\{[^}]*\}',lambda m:' {} ',body)
        d[lab]=body.split()
    return d
def nz(g): # same token whatever the order of ? and _x
    q='?' in g; g=g.replace('?',''); return g+('?' if q else '')
A,B=load(sys.argv[1]),load(sys.argv[2]); same=n=0
pages=[]
for k in list(A)+list(B):
    p=re.sub(r'(\d\d i?|\d\di?|CW)$','',k)
    if p not in pages: pages.append(p)
for p in pages:
    a=[(k,i,nz(g)) for k in A if k.startswith(p) and not k.endswith('CW') for i,g in enumerate(A[k],1) if g!='{}']
    b=[(k,i,nz(g)) for k in B if k.startswith(p) and not k.endswith('CW') for i,g in enumerate(B[k],1) if g!='{}']
    s=difflib.SequenceMatcher(None,[x[2] for x in a],[x[2] for x in b],autojunk=False); n+=len(a)
    for o,i,j,x,y in s.get_opcodes():
        if o=='equal': same+=j-i; continue
        print(p,a[i][:2] if i<len(a) else '-','A:',' '.join(t[2] for t in a[i:j]),'| B:',b[x][:2] if x<len(b) else '-',' '.join(t[2] for t in b[x:y]))
print('groups A',n,'identical',same)
