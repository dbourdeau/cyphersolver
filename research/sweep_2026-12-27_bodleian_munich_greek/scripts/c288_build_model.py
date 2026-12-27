import re,glob,unicodedata,sys,numpy as np
A='αβγδεζηθικλμνξοπρστυφχψω'; IX={c:i for i,c in enumerate(A)}
def nm(t):
    t=unicodedata.normalize('NFD',t.lower()); return [IX[c] for c in t.replace('ς','σ').replace('ϲ','σ') if c in IX]
X=[]
for f in glob.glob('tx/*.xml'):
    t=open(f,encoding='utf8').read(); t=t[t.find('<body'):]; t=re.sub(r'<note.*?</note>','',t,flags=re.S); t=re.sub(r'<[^>]+>',' ',t); x=nm(t); print(f,len(x)); X.append(x[:900000])
x=nm(open('C:/Users/dbour/cypher/lang/corpora/el-gutenberg-demotic.txt',encoding='utf8').read()); print('demotic',len(x)); X.append(x)
C=np.zeros((24,)*4); u=np.zeros(24)
for x in X:
    x=np.array(x); np.add.at(C,(x[:-3],x[1:-2],x[2:-1],x[3:]),1)
c3=C.sum(0); c2=c3.sum(0); c1=c2.sum(0); p1=c1/c1.sum(); p2=(c2+5*p1)/(c2.sum(1,keepdims=True)+5); p3=(c3+5*p2)/(c3.sum(2,keepdims=True)+5); p4=(C+3*p3)/(C.sum(3,keepdims=True)+3)
np.save('g4.npy',np.log(p4).astype('f4')); np.save('corp.npy',np.array(sum((x[:200000] for x in X),[]),dtype='i1'))
