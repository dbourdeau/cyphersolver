"""Abydos graffito no. 22: does the standard scribes' key read the cipher part of ll. 2-3?
The argument is a folder holding nt.zip, the Sahidic New Testament of Coptic SCRIPTORIUM in TreeTagger (.tt) form; not committed.
Each decipherment is cut into New Testament word forms in the best way (sum of log word frequency; letters outside a word cost
a fixed penalty) and compared with the same signs under random keys. Output in key_test.txt."""
import sys,re,html,unicodedata,zipfile,math,random,collections
A='αβγδεϛζηθικλμνξοπϥρστυφχψωϡϣϩϫϭϯ'
COP=dict(zip('ⲁⲃⲅⲇⲉⲋⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡϥⲣⲥⲧⲩⲫⲭⲯⲱⳁϣϩϫϭϯ',A)); BACK={v:k for k,v in COP.items()}
norm=lambda t:''.join(COP.get(c,'') for c in unicodedata.normalize('NFD',t.lower()))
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
random.seed(22); N=20000
print('word forms',len(W),'tokens',T,'| random keys per test',N)
for name,s in (('twelve signs','κεδϩθεθελλχθ'),('eleven signs, delta left out','κεϩθεθελλχθ'),('thirteen signs, with the mu that opens l. 2','μκεδϩθεθελλχθ')):
    x,w=seg(dec(s,STD)); print(name,'|',show(s),'->',show(w),'| score %.1f'%x)
    for bars in (True,False):
        for kind,lab in (('pairs','letters paired at random inside each row of nine'),('rows','each row of nine shuffled'),('any','all letters shuffled')):
            best=[seg(dec(s,rnd(kind,bars))) for _ in range(N)]; h=sorted((b for b in best if b[0]>=x),reverse=True)
            print('   %s; %s: %d of %d do as well (%.2f%%); mean %.1f'%('bars = e kept' if bars else 'bars shuffled too',lab,len(h),N,100*len(h)/N,sum(b[0] for b in best)/N), '; '.join(show(b[1]) for b in h[:3]))
