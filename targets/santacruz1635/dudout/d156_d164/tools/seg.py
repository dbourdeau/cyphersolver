import json,math,re,unicodedata,sys,difflib
lex=json.load(open('lex.json'))
tot=sum(lex.values())
for w in [x for x in lex if len(x)==1 and x not in 'aoyeu']: del lex[w]
def lp(w): return math.log(lex[w]/tot)
def seg(s):
    n=len(s); best=[(0,None)]+[(-1e9,None)]*n
    for i in range(1,n+1):
        for j in range(max(0,i-14),i):
            w=s[j:i]
            if w in lex: sc=best[j][0]+lp(w)
            else: sc=best[j][0]-12-3*len(w)
            if sc>best[i][0]: best[i]=(sc,j)
    o=[];i=n
    while i>0: j=best[i][1]; o.append(s[j:i]); i=j
    return o[::-1]
def clean(f):
    t=open(f).read().replace('∅','')
    t=unicodedata.normalize('NFD',t.lower()); return re.sub(r'[^a-z]','',t)
for P in sys.argv[1:]:
    A=seg(clean(f'{P}_p1_dec.txt')); B=seg(clean(f'{P}_p2_dec.txt'))
    sm=difflib.SequenceMatcher(None,A,B,autojunk=False)
    out=[];c={'s':0,'p':0,'i':0}
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for w in A[i1:i2]:
                if w in lex: out.append(w);c['s']+=1
                else: out.append('‹'+w+'›');c['i']+=1
        else:
            wa=' '.join(A[i1:i2]);wb=' '.join(B[j1:j2])
            out.append('{'+wa+'|'+wb+'}');c['p']+=1
    open(f'{P}_reading_auto.txt','w').write(' '.join(out))
    n=sum(c.values());print(P,c,n,'sur%',round(100*c['s']/n,1))
