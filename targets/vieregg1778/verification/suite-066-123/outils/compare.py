# compare.py n1 n2 publiee... : nombres et mots d'epoque des deux copies, entre elles et avec la transcription publiee ; puis lignes en clair differentes
import sys,re,difflib
P=['066g','072d','073g','073d','123d']
def nums(t):
    t=re.sub(r'\b([A-Z])\. ?(?=\d)',r'\1',t)
    return re.findall(r'\{[^}]*\}|[A-Z?]?[\d?]*\d[\d?]*',t)
def lit(f):
    d={p:[] for p in P}
    for l in open(f):
        m=re.match(r'(\w+)\.\w+: ?(.*)',l.strip())
        if m and m[1] in d: d[m[1]].append(m[2].split('#')[0].strip())
    return d
a,b=lit(sys.argv[1]),lit(sys.argv[2])
A=[x for p in P for l in a[p] for x in nums(l)];B=[x for p in P for l in b[p] for x in nums(l)]
C=[]
for f in sys.argv[3:]:
    for l in open(f):
        if l[0]!='#': C+=nums(re.sub(r'^\S+: ','',l))
def d(n,x,y):
    s=difflib.SequenceMatcher(None,x,y,False);print(n,len(x),len(y),'egaux',sum(k.size for k in s.get_matching_blocks()))
    for t,i,j,k,l in s.get_opcodes():
        if t!='equal': print('   ',x[max(0,i-1):i],x[i:j],'|',y[k:l])
d('n1/n2',A,B);d('n1/publiee',A,C);d('n2/publiee',B,C)
for p in P:
    x=' '.join(a[p]).split();y=' '.join(b[p]).split();s=difflib.SequenceMatcher(None,x,y,False)
    print(p,len(x),len(y))
    for t,i,j,k,l in s.get_opcodes():
        if t!='equal': print('   ',' '.join(x[max(0,i-1):j]),'|',' '.join(y[max(0,k-1):l]))
