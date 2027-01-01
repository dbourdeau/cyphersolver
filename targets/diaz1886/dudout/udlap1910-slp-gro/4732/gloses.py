"""After the measurement, description only. usage: python3 -I -B gloses.py table_slp.tsv glosses.tsv"""
import collections,sys,re,unicodedata
def norm(s): return re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower()))
T={int(l.split('\t')[0]):l.rstrip('\n').split('\t') for l in list(open(sys.argv[1],encoding='utf-8'))[1:]}
band=lambda x:'+961 (to 1334)' if x<=1334 else '+960 (1341-4722)' if 1341<=x<=4722 else '+951 (from 5407)' if x>=5407 else 'none'
C=collections.Counter();B=collections.Counter();D=[];rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[2],encoding='utf-8')][1:]
for f,o,g,w,*_ in rows:
    x=int(g.rstrip('?')); v=T.get(x); q=norm(w.replace('(?)',''))
    k='no pencil' if not q else 'no value' if not v else 'same' if v[1]==q else 'differs'
    C[f,k]+=1
    if v: B[band(x),v[3],'seen in 1910' if v[5]=='yes' else 'new']+=1
    if k=='differs': D.append((f,o,g,w,v[1]))
for k,n in sorted(C.items()): print(*k,n,sep='\t')
print('# pencil and table differ:'); [print(*d,sep='\t') for d in D]
print('# groups with a value, by step and source'); [print(*k,n,sep='\t') for k,n in sorted(B.items())]
