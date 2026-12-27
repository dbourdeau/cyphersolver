"""Bawit chapel XVII no. XIII: does the usual scribes' key read it? The argument is a folder holding nt.zip, the Sahidic New Testament
of Coptic SCRIPTORIUM in TreeTagger (.tt) form; not committed. Each line is deciphered as printed, with no letter changed, and cut into
New Testament word forms in the best way; compared with the clear letters and with random keys. Output in key_test.txt.
The names (Apollo, Anoup, Phib) are not favoured: the word list is that of the New Testament."""
A='αβγδεϛζηθικλμνξοπϥρστυφχψωϡϣϩϫϭϯ'
COP=dict(zip('ⲁⲃⲅⲇⲉⲋⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡϥⲣⲥⲧⲩⲫⲭⲯⲱⳁϣϩϫϭϯ',A)); BACK={v:k for k,v in COP.items()}
norm=lambda t:''.join(COP.get(c,'') for c in unicodedata.normalize('NFD',t.lower()))
import sys,re,html,unicodedata,zipfile,math,random,collections
W=collections.Counter(); z=zipfile.ZipFile(sys.argv[1]+'/nt.zip')
for n in z.namelist():
    if n.endswith('.tt'):
        t=html.unescape(z.read(n).decode('utf8'))
        for w in re.findall(r'<norm_group [^>]*?norm_group="([^"]*)"',t)+re.findall(r'<norm [^>]*?norm="([^"]*)"',t): W[norm(w)]+=1
T=sum(W.values()); LP={w:math.log(c/T) for w,c in W.items() if w}
def seg(s):
    b=[0.]+[-1e9]*len(s); bk=[0]*(len(s)+1)
    for j in range(1,len(s)+1):
        for i in range(max(0,j-12),j):
            v=LP.get(s[i:j], -13. if j-i==1 else None)
            if v is not None and b[i]+v>b[j]: b[j]=b[i]+v; bk[j]=i
    o=[]; j=len(s)
    while j: o.append(s[bk[j]:j]); j=bk[j]
    return b[-1],' '.join(o[::-1])
STD={c:c for c in A}
for r in range(3):
    row=A[r*9:r*9+9]; STD.update(zip(row,row[::-1]))
def rnd(kind,bars):
    """bars=True keeps three bars = e, so that only the letters are shuffled."""
    k=dict(STD); rows=[[c for c in A[r*9:r*9+9] if not(bars and c=='ε')] for r in range(3)]
    if kind=='any': rows=[rows[0]+rows[1]+rows[2]]
    for row in rows:
        p=list(row); random.shuffle(p)
        if kind!='pairs': k.update(zip(row,p)); continue
        if len(p)%2: k[p[-1]]=p[-1]
        for a,b in zip(p[0:len(p)//2*2:2],p[1::2]): k[a]=b; k[b]=a
    return k
dec=lambda s,k:''.join(k[c] for c in s)
show=lambda s:''.join(BACK.get(c,c) for c in s)
random.seed(17); N=20000
L=[norm(l) for l in open('signs.txt',encoding='utf8') if not l.startswith('#')]
def tot(k): r=[seg(dec(l,k)) for l in L]; return sum(x for x,_ in r),' / '.join(w for _,w in r)
print('word forms',len(W),'| letters',sum(map(len,L)),'| random keys per test',N)
x,w=tot(STD); print('usual key:  score %.1f'%x,show(w)); p,pw=tot({c:c for c in A}); print('taken as plain text: score %.1f'%p,show(pw))
for kind,lab in (('pairs','letters paired at random inside each row of nine'),('rows','each row of nine shuffled'),('any','all letters shuffled')):
    b=[tot(rnd(kind,False)) for _ in range(N)]; h=sorted((q for q in b if q[0]>=x),reverse=True)
    print(lab,': %d of %d do as well; mean %.1f, best %.1f'%(len(h),N,sum(q[0] for q in b)/N,max(q[0] for q in b)),'|',show(max(b)[1]))
