"""Is the odd line a letter-for-letter coding of its plain twin?  twin_sub.py twins.tsv
Slides the odd line's letters along the twin's and scores windows with a consistent one-to-one letter map that is not the plain text.
Control: the same odd line against another row's twin text."""
import sys,re,unicodedata,collections
def L(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c)).replace('v','u').replace('j','i')
    return [w for w in re.findall('[a-z]+',t)]
def best(o,t):
    b=(0,'','')
    for a in o:
        if len(a)<6:continue
        for w in t:
            if len(w)!=len(a):continue
            d=sum(x!=y for x,y in zip(a,w))
            if d<2:continue
            f=dict(zip(a,w));g=dict(zip(w,a))
            if any(f[x]!=y or g[y]!=x for x,y in zip(a,w)):continue
            rep=len(a)-len(f)                      # repeats that had to agree
            same=sum(x==y for x,y in zip(a,w))
            s=rep*2+same-0.5*d+(3 if all((x==y) or (y in 'aeiou') for x,y in zip(a,w)) else 0)
            if s>b[0]:b=(s,a,w)
    return b
R=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf8')]
H=[];C=[]
for i,r in enumerate(R):
    o=L(r[4]);H.append((best(o,L(r[8])),r));C.append(best(o,L(R[(i+997)%len(R)][8]))[0])
for c in(4,5,6,7,8,9,10):print('score >=',c,'real',sum(h[0][0]>=c for h in H),'control',sum(x>=c for x in C))
H.sort(key=lambda h:-h[0][0])
for (s,a,w),r in H[:70]:print(s,a,w,'|',r[1][-28:],r[3],'|',r[4][:70])
