import re,sys,difflib,unicodedata
def L(f):
    d={};c=None
    for l in open(f,encoding='utf8'):
        m=re.match(r'\[(\d+)\.0*(\d+)',l)
        if m: c=m.group(1); d.setdefault(c,''); continue
        if l[:2] in('H:','S:','C:','N:') or not c: continue
        d[c]+=l
    r={}
    for k,t in d.items():
        t=re.sub(r'\{x:[^}]*\}','',t); t=re.sub(r'\{ins:([^}]*)\}',r'\1',t); t=re.sub(r'-\n\s*','',t)
        t=''.join(ch for ch in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(ch))
        r[k]=re.findall(r'[a-z0-9/%]+',t)
    return r
A,B=L(sys.argv[1]),L(sys.argv[2]); n=x=0
print('seulement A',set(A)-set(B),'seulement B',set(B)-set(A))
for k in A:
    if k not in B: continue
    n+=len(A[k])
    for o,a,b,c,d in difflib.SequenceMatcher(None,A[k],B[k],False).get_opcodes():
        if o!='equal': x+=max(b-a,d-c); print(k,' '.join(A[k][a:b]),'|',' '.join(B[k][c:d]))
print('mots',n,'ecarts',x)
