import re,gzip,json,math,random,itertools,collections,sys
C=sys.argv[1]; S='../sheets/'
rows=[l.rstrip('\n').split('\t') for l in open(S+'v181_table_blind.tsv')]
L=rows[0][4:]; T=[r[4:] for r in rows[1:4]]
idx={int(v):i for i,r in enumerate(rows[1:4]) for v in r[1:4]}
pos=[{int(v):j for j,v in enumerate(t)} for t in T]
assert all(sorted(p)==list(range(1,24)) for p in pos) and len(L)==23
t=[l for l in open('target_transcription.txt') if not l.startswith('#')][0]
t=re.sub(r'\{[^}]*\}',' ',t); nums=[int(x) for x in re.findall(r'\d+',t)]
seq=[];r=None
for n in nums:
    if n in idx: r=idx[n]
    elif n<=23: seq.append((r,pos[r][n]))
def fold(s):
    s=s.lower()
    for a,b in (('å','aa'),('æ','e'),('ø','o'),('ö','o'),('ä','e'),('ü','u'),('ÿ','y'),('ß','ss'),('j','i'),('v','u'),('w','u')): s=s.replace(a,b)
    return re.sub('[^a-z]','',s)
txt=''
for f in ('sehested1657/reading.md','vibejuel1649/reading_old.md','vibejuel1649/reading.md','vibejuel1649/decryption.txt','juel1647/reading_chancellor.md','juel1647/reading_king.md'):
    try: x=open(f'{C}/targets/{f}').read(); txt+=fold(x); print('corpus',f,len(x))
    except FileNotFoundError: print('absent',f)
lx=json.load(gzip.open(f'{C}/lang/lexicons/da.json.gz')); 
w=lx if isinstance(lx,(list,dict)) else []
if isinstance(w,dict): w=w.get('words',w)
c3=collections.Counter();c2=collections.Counter()
def add(s,k=1):
    for i in range(len(s)-2): c3[s[i:i+3]]+=k; c2[s[i:i+2]]+=k
add(txt)
for x in list(w): add(fold(str(x)),0.05)
def sc(s): return sum(math.log((c3[s[i:i+3]]+.1)/(c2[s[i:i+2]]+2.6)) for i in range(len(s)-2))/(len(s)-2)
def dec(perm): return ''.join(perm[r][j] for r,j in seq)
Lf=[fold(x) for x in L]
true=dec([Lf]*3); st=sc(true)
random.seed(260610); n1=[]
for _ in range(5000):
    p=[random.sample(Lf,23) for _ in range(3)]; n1.append(sc(dec(p)))
rot=[Lf[k:]+Lf[:k] for k in range(23)]
n2=sorted(((sc(dec(p)),dec(p)) for p in itertools.product(rot,repeat=3)),reverse=True)
print('decode',true,'letters',len(seq),'score %.3f'%st)
print('N1 mean %.3f max %.3f, >= true: %d of 5000'%(sum(n1)/5000,max(n1),sum(x>=st for x in n1)))
print('N2 size',len(n2),'above true:',sum(x>st for x,_ in n2)); print('N2 best others',[ (round(a,3),b) for a,b in n2 if b!=true][:5])
