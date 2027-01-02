"""Numbers among words, and ciphers with several numbers for a letter. usage: nums2.py flat_dir out_prefix workers
long     40 or more numbers in a row (words between them allowed up to 1 in 6), not counting up or down, 12+ different ones, with pairs of numbers that come back more often than chance. Scores: z of repeated neighbouring pairs against 200 shuffles.
mixed    stretches of 8 lines of running prose with five or more bare numbers of 2-3 figures that stand between small words and not next to a unit, a date, a book reference or money, where the same numbers come back and do not simply rise.
"""
import fl,re,sys,math,itertools,collections,numpy as np
core=fl.core;A=core.A
MK=re.compile('[\u0300-\u036f\u1dc0-\u1dff\ue000-\uf8ff]+')
TOK=re.compile(r'[^\s.,·:;/|¶()\[\]]+');FIG=re.compile(r'\d{1,3}$')
UN=re.compile(r'^(?:ca|cap|capitul|c|ps|psal|li|lib|libr|liur|liv|ll|s|sol|solid|d|den|denar|flor|fl|duc|gr|gra|grad|min|mi|f|fo|fol|foli|folio|feuil|an|ans|anno|annis|anni|a|die|dies|iour|iours|mil|mile|milia|mille|cent|q|qu|ar|art|dist|di|xx|uncia|unc|unz|onces|lb|libras|marc|mar|m|n|nu|no|nro|ver|vers|uers|re|reg|math|mt|mr|lc|luc|io|ioh|gen|ex|ro|cor|heb|ecc|ysa|ier|dan|iob|pag|item|it|aug|sept|oct|nou|dec|ian|feb|mart|apr|mai|iun|iul|kal|id|non|hor|hora|heures|pars|part|partes|gradus|minuta|secunda|numer\w*|lun\w*|sol\w*|aur\w*|cicl\w*|epact\w*)$')
def work(f):
    Lg=[];Mx=[];Iw=[];rn=np.random.default_rng(1)
    for b in fl.books(f):
        t=None;cur=[];miss=0;N={}
        for n,l in enumerate(b.L):
            if not any('0'<=c<='9' for c in l):
                w=l.count(' ')+1
                if cur:miss+=w
                if cur and miss>max(6,len(cur)/6):_long(cur,b,Lg,rn);cur=[];miss=0
                continue
            T=TOK.findall(MK.sub('',l))
            for i,w in enumerate(T):
                if FIG.match(w) and w.isascii():
                    cur.append((int(w),n))
                    if len(w)>=2:
                        p=T[i-1].lower() if i else '';q=T[i+1].lower() if i+1<len(T) else ''
                        if p.isalpha() and q.isalpha() and len(p)>1 and len(q)>1 and not UN.match(re.sub(r'[^a-z]','',p.replace('v','u'))) and not UN.match(re.sub(r'[^a-z]','',q.replace('v','u'))):N.setdefault(n,[]).append(int(w))
                elif cur:
                    miss+=1
                    if miss>max(6,len(cur)/6):_long(cur,b,Lg,rn);cur=[];miss=0
        _long(cur,b,Lg,rn)
        ks=sorted(N);i=0
        while i<len(ks):
            j=i;v=[]
            while j<len(ks) and ks[j]<ks[i]+8:v+=N[ks[j]];j+=1
            if len(v)>=5:
                d=np.diff(v);up=(d>=0).mean();rep=len(v)-len(set(v))
                if up<.85 and sum(1000<=a<1600 for a in v)<2:Mx.append((round(rep*2+len(v)/2+len(set(v))/4,1),len(v),rep,*b.head(),b.PG[ks[i]],ks[i],' '.join(map(str,v)),' / '.join(b.L[ks[i]:ks[i]+8])[:400]));i=j;continue
            i+=1
    return [(0,)+r for r in Lg]+[(1,)+r for r in Mx]
def _long(c,b,O,rn):
    if len(c)<40:return
    v=np.array([a for a,_ in c]);d=np.diff(v);k=len(set(v.tolist()))
    if k<12 or (np.abs(d)<=1).mean()>.25 or not .3<(d>0).mean()<.7:return
    g=lambda v:len(v)-1-len(set((v[:-1]*1000+v[1:]).tolist()))
    r=g(v);s=[g(rn.permutation(v)) for _ in range(200)];z=(r-np.mean(s))/(np.std(s)+.5)
    # tables go down in columns: same step again and again
    st=collections.Counter(d.tolist()).most_common(1)[0][1]/len(d)
    O.append((round(float(z),1),len(v),k,round(st,2),*b.head(),b.PG[c[0][1]],c[0][1],' '.join(map(str,v[:90].tolist())),' / '.join(b.L[c[0][1]:c[0][1]+5])[:300]))
if __name__=='__main__':
    d,o,n=sys.argv[1:4];fl.run(work,d,n,o+'.all');R=[l.rstrip('\n').split('\t') for l in open(o+'.all',encoding='utf8')]
    for k,e in enumerate(('long','mixed')):
        q=sorted((r[1:] for r in R if r[0]==str(k)),key=lambda r:-float(r[0]));open(f'{o}.{e}.tsv','w',encoding='utf8',newline='\n').writelines('\t'.join(r)+'\n' for r in q);print(e,len(q))
