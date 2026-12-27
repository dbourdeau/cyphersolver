"""Decode the letters of this folder with ../key.tsv and compare each word with the clerk's word (the "^" lines).
python compare.py [transcription files]: prints the counts; without arguments it also writes decoded_67-*.txt here.
The clerk's words are matched in order by a simple alignment, so the counts can differ by a few from a count by hand.
"""
import re,csv,pathlib,sys
sys.stdout.reconfigure(encoding='utf8')
H=pathlib.Path(__file__).resolve().parent
KF=H.parent/'key.tsv'
K={r['figure']:r['value'] for r in csv.DictReader(open(KF,encoding='utf8'),delimiter='\t')}
K['4650']='europe';K['4040']='french'   # code words in 67/90 and 67/92 only, from the clerk's words
def val(t,K):
    f=re.sub(r'\D','',t)
    if f in K and len(f)==4:return K[f]
    f=re.sub('[12]','',f)
    if f in('','0','00'):return ''
    return ''.join([K.get(f,'<'+f+'>')])*(2 if '*' in t else 1)
def words(line):
    line=re.sub(r'\[[^\]]*\]?|\([^)]*\)?',' ',line)
    return re.findall(r'\d+[*?]*[,.]?',line)
def pages(f):
    P=[];cur=None
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('@im'):cur=[l[1:],[],[]];P.append(cur);continue
        if l.startswith('#') or cur is None:continue
        if l.startswith('^'):cur[2]+=l[1:].split()
        else:cur[1]+=[l]
    return P
def dec(f,K):
    out=[];w='';open_=False;page=None
    for p,ls,cl in pages(f):
        for l in ls:
            for t in words(l):
                if not w: page=p
                w+=val(t,K);open_=True
                if t.endswith('.'):
                    if w:out.append((page,w))
                    w='';open_=False
            if re.search(r'\[\.\.\.\]\s*$',l) and w: pass
    if w:out.append((page,w))
    return out
n=lambda s:re.sub('[^a-z]','',s.lower()).replace('v','u').replace('j','i')
c=lambda s:re.sub(r'(.)\1',r'\1',s)
import difflib
def cls(a,b):
    if a==b:return 'equal'
    if c(a)==c(b):return 'double'
    if (a,b) in(('gout','gouernment'),('h','harford'),('gouernment','gout'),('gout','gouernments')):return 'short'
    r=difflib.SequenceMatcher(None,a,b).ratio()
    return 'other' if r>=.6 else None
def align(D,C):
    A=[n(x) for x in D];B=[n(x) for x in C]
    sc={'equal':4,'double':3.5,'short':3,'other':2,None:-9}
    M=[[0]*(len(B)+1) for _ in range(len(A)+1)];T={}
    for i in range(1,len(A)+1):
        for j in range(1,len(B)+1):
            k=cls(A[i-1],B[j-1])
            o=[(M[i-1][j-1]+sc[k],k or 'x'),(M[i-1][j],'-'),(M[i][j-1],'|')]
            M[i][j],T[i,j]=max(o,key=lambda x:x[0])
    i,j=len(A),len(B);res=[]
    while i:
        t=T.get((i,j),'-')
        if t=='-':res.append((D[i-1],'','none'));i-=1
        elif t=='|':j-=1
        else:res.append((D[i-1],C[j-1],t));i-=1;j-=1
    return res[::-1]
if __name__=='__main__':
    from collections import Counter
    files=[pathlib.Path(a) for a in sys.argv[1:]] or sorted(H.glob('transcription_67-*.txt'))
    for f in files:
        D=dec(f,K);C=[w for p in pages(f) for w in p[2]];head=[]
        if f.name=='transcription_67-74.txt':head,D=D[:91],D[91:]   # the first 91 words have no clerk's words (see ../reading_67-74.md)
        R=align([w for _,w in D],C);ct=Counter(r[2] for r in R)
        print(f.name,len(D),'words',dict(ct),'figures',sum(len(words(l)) for p in pages(f) for l in p[1]))
        if len(sys.argv)==1:
            out=['# Written by compare.py. word as the key gives it | word of the clerk | equal, double (a double letter written once), short (short form), other, none (not matched)']
            out+=[f'{w} | - | no clerk word' for _,w in head]+[' | '.join(r) for r in R]
            (H/f.name.replace('transcription','decoded')).write_text('\n'.join(out)+'\n',encoding='utf8',newline='\n')
