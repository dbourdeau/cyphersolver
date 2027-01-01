"""verse_initials.py DIR: DIR holds the unpacked npm package morphhb (OpenScriptures Hebrew Bible). Tests the 39 three-letter names of
BnF Hebreu 851, view 159, against the letters, word initials and word finals of the whole Bible, with shuffled controls.
Result: initials of Psalm 91."""
import re,sys,glob,collections
F=dict(zip('ךםןףץ','כמנפצ'))
B=[]
for p in glob.glob(sys.argv[1]+'/package/wlc/*.xml'):
    x=open(p,encoding='utf8').read()
    for m in re.finditer(r'<verse osisID="([^"]+)">(.*?)</verse>',x,re.S):
        t=re.sub(r'<note.*?</note>','',m[2],flags=re.S)
        ws=[''.join(F.get(c,c) for c in re.sub('<.*?>','',w) if 'א'<=c<='ת') for w in re.findall(r'<w [^>]*>(.*?)</w>',t,re.S)]
        B.append((m[1],[w for w in ws if w]))
print(len(B))
b=["יבע קשי אלמ ואה ככה ימי מהב ילו כתב ואל המל מיי מבי","מיינ ימא ומא ליד כתי דהב אימ עשמ להא רול יבב מיל לבד","עבי פתב רעש והת כוב בחו אבא שינ עאב איב שמי יאמ לקי"]
b[1]=b[1].replace('מיינ','מינ')
b=[s.split() for s in b]; print([len(x) for x in b])
S={}
for k,x in enumerate(b):
    for j in range(3): S[f'b{k+1}col{j+1}']=''.join(w[j] for w in x)
    S[f'b{k+1}run']=''.join(x)
for j in range(3): S[f'all{j+1}']=''.join(w[j] for x in b for w in x)
for q in range(13): pass
S['cross']=''.join(b[k][i] for i in range(13) for k in range(3))
for q in range(3): S[f'c{q+1}x']=''.join(b[k][i][q] for i in range(13) for k in range(3))
L=''.join(''.join(w) for _,w in B); I=''.join(x[0] for _,w in B for x in w); E=''.join(x[-1] for _,w in B for x in w)
lp=[r for r,w in B for c in ''.join(w)]; ip=[r for r,w in B for _ in w]
import random
def best(s,T,P,n):
    # longest seed match and hamming best via numpy
    import numpy as np
    a=np.frombuffer(T.encode('utf-16-le'),dtype='u2'); t=np.frombuffer(s.encode('utf-16-le'),dtype='u2')
    h=np.zeros(len(a)-len(t)+1,dtype='u1')
    for i,c in enumerate(t): h+=(a[i:len(a)-len(t)+1+i]==c)
    j=int(h.argmax()); return int(h[j]),P[j],T[j:j+len(s)]
random.seed(1)
for k,s in S.items():
    for d,q in(('',s),('rev',s[::-1])):
        for nm,T,P in(('letters',L,lp),('initials',I,ip),('finals',E,ip)):
            h,p,t=best(q,T,P,0); z=''.join(random.sample(q,len(q))); c=best(z,T,P,0)[0]
            print(k,d,nm,f'{h}/{len(q)}',p,'control',c,'***' if h>=c+4 else '',t if h>=c+4 else '')
