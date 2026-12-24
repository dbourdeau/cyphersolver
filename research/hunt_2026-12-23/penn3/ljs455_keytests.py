"""Held and common keys run on LJS 455 ff. 60v-61r, each against 60 copies of the text with the signs shuffled. Signs a key does not cover break the run."""
import numpy as np
from ljs455_solve import base,T,alpha,c,sys
ABJ='ابجدهوزحطيكلمنسعفصقرشتثخذضظغ'; ALF='ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
L={'A':'ا','B':'ب','C':'ب','Br':'ز','H':'ح','D':'د','Z':'ذ','R':'ر','S':'س','X':'ص','T':'ط','T+':'ظ','O':'ع','Fe':'ف','K':'ك','Lc':'ل','M':'م','N':'ن','Cn':'ن','h':'ه','o':'ه','W':'و','Y':'ي','E':'م','q':'ق'}
DIG={'9':'ط','3':'ج','2':'ب','V':'ز','^':'ح'}
full=[c.norm(c.b[k],c.B1) for k in sorted(c.b)]
def sc(runs,key):
    s=n=0
    for q in runs:
        v=[alpha.index(key[x]) if x in key else -1 for x in q]
        for i in range(len(v)-3):
            if min(v[i:i+4])>=0: s+=T[tuple(v[i:i+4])];n+=1
    return (s/n if n>=20 else -9),n
def keys():
    k0={**L,**DIG}
    yield 'letters as themselves, digits by abjad value',k0
    yield 'Arabe 2562 key',{'o':'ا','A':'ل','2':'ت','O':'م','V':'د','^':'ر','W':'و','K':'ك','h':'ه','H':'ج','X':'ض','La':'ف','T':'ط','Cn':'ن','Un':'ن','Y':'ي','E':'خ','q':'ق'}
    yield 'Arabe 2562 key, ring=b',{'o':'ب','A':'ل','2':'ت','O':'م','V':'د','^':'ر','W':'و','K':'ك','h':'ه','H':'ج','X':'ض','La':'ف','T':'ط','Cn':'ن','Un':'ن','Y':'ي','E':'خ','q':'ق'}
    for nm,o in(('abjad',ABJ),('alphabetical',ALF)):
        for a in (1,3,5,9,11,13,15,17,19,23,25,27):
            for b in range(28):
                if a==1 and b==0: continue
                yield f'{nm} affine {a}x+{b}',{s:o[(a*o.index(l)+b)%28] for s,l in k0.items()}
        yield nm+' reversed pairs',{s:o[27-o.index(l)] for s,l in k0.items()}
        yield nm+' half swap',{s:o[(o.index(l)+14)%28] for s,l in k0.items()}
        yield nm+' neighbours swapped',{s:o[o.index(l)^1] for s,l in k0.items()}
K=list(keys())
def best(runs): 
    r=[(sc(runs,k)[0],nm) for nm,k in K]; return max(r),r
for nm,runs in(('as written',full),('alif dropped',[[x for x in q if x!='A'] for q in full])):
    b,r=best(runs); print('==',nm,len(K),'keys; best',b); print('  ',r[:3])
    rng=np.random.default_rng(0);S=[];F=[]
    for _ in range(60):
        f=sum(runs,[]);rng.shuffle(f);o=[];p=0
        for q in runs:o.append(f[p:p+len(q)]);p+=len(q)
        x=best(o);S.append(x[0][0]);F.append([v[0] for v in x[1][:3]])
    print('   best key on 60 shuffles: mean %.3f max %.3f; share of shuffles at or above the text %.2f'%(np.mean(S),max(S),np.mean([v>=b[0] for v in S])))
    print('   first three keys, share of shuffles at or above:',[round(float(np.mean([f[i]>=r[i][0] for f in F])),2) for i in range(3)])
