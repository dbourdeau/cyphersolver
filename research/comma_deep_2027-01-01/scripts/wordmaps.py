"""Three searches on single words, added up page by page. usage: wordmaps.py flat_dir vocab_dir out_prefix workers
dots    words with dots for vowels (f:m:n.): every dot group may be any vowel; control = same dots, consonants in another order
bare    three or more words in a row, of 4+ letters, without any vowel or abbreviation sign
maps    words unknown as written that become common words when the letters are taken as Greek or runic shapes misread as Latin ones, or when letters change places in pairs, or one letter is moved from end to end.
        controls: same letters changed to the wrong ones; pairs taken from the second letter on
out_prefix.dots.tsv, .bare.tsv, .maps.tsv: weight, words, system, id, date, man, page, line, words found"""
import fl,re,sys,math,itertools,random,numpy as np
core=fl.core;njit=core.njit;A=core.A;IX=core.IX
def mp(d):
    m=np.arange(26,dtype=np.uint8)
    for a,b in zip(*d.split('>')):m[IX[a]]=IX[b]
    return m
MAPS=[('greek capitals',1,mp('hpcy>ersu')),('greek capitals b',1,mp('hp>er')),('greek small',1,mp('unp>ner')),('greek small b',1,mp('unpo>ners')),('runes a',1,mp('mfnxhp>eaugcu')),('runes b',1,mp('mftnxh>eonugc')),
 ('ctl greek cap',0,mp('hpcy>rues')),('ctl greek cap b',0,mp('hp>re')),('ctl greek small',0,mp('unp>ren')),('ctl greek small b',0,mp('unpo>resn')),('ctl runes a',0,mp('mfnxhp>gucuae')),('ctl runes b',0,mp('mftnxh>ngocue'))]
NM=[m[0] for m in MAPS]+['pairs swapped','ctl pairs from 2nd','first letter last','last letter first','ctl 1st and 3rd swapped','ctl 2nd letter last'];TB=np.stack([m[2] for m in MAPS])
@njit(cache=True)
def scan(x,df,TB,out):
    n=len(x);i=0;c=0;y=np.zeros(32,np.uint8);nm=len(TB)
    while i<n:
        if x[i]==0 or x[i]==25:i+=1;continue
        j=i;ok=True
        while j<n and x[j]!=0 and x[j]!=25:
            if x[j]==24:ok=False
            j+=1
        L=j-i
        if ok and 5<=L<=20:
            f=core.wdf(x,i,j,df)
            if f<=2:
                for s in range(nm+6):
                    ch=0
                    if s<nm:
                        for q in range(L):y[q]=TB[s][x[i+q]];ch+=y[q]!=x[i+q]
                    else:
                        for q in range(L):y[q]=x[i+q]
                        if s-nm<2:
                            for q in range(s-nm,L-1,2):y[q],y[q+1]=y[q+1],y[q]
                            ch=2 if L>=6 else 0
                        elif s-nm==2:
                            for q in range(L-1):y[q]=x[i+q+1]
                            y[L-1]=x[i];ch=2 if L>=6 else 0
                        elif s-nm==3:
                            for q in range(1,L):y[q]=x[i+q-1]
                            y[0]=x[j-1];ch=2 if L>=6 else 0
                        elif s-nm==4:y[0],y[2]=y[2],y[0];ch=2 if L>=6 else 0
                        else:
                            for q in range(1,L-1):y[q]=x[i+q+1]
                            y[L-1]=x[i+1];ch=2 if L>=6 else 0
                    if ch<2:continue
                    g=core.wdf(y,0,L,df)
                    if g>=100 and c<len(out):
                        out[c,0]=i;out[c,1]=j;out[c,2]=s;out[c,3]=g;out[c,4]=f;c+=1
        i=j
    return c
DOT=re.compile(r'(?<![^\s.:·])[^\W\d_]{0,4}(?:[.:·⁘⁙∴⁝]+[^\W\d_]{1,4}){2,}[.:·⁘⁙∴⁝]*')
SP=re.compile(r'[.:·⁘⁙∴⁝]+');VO=set('aeiouyv')
BARE=re.compile(r'(?:\b[bcdfghklmnpqrstxz]{4,}\b[ ]?){3,}')
VT=[np.array([IX[c] for c in q],np.uint8) for q in 'aeiou']
def dotword(seg,start,end):
    """seg: letter pieces; dots between each pair, and before/after when start/end"""
    k=len(seg)-1+start+end
    if k>6:return 0,''
    best=(0,'')
    for v in itertools.product('aeiou',repeat=k):
        v=list(v);w=(v.pop(0) if start else '')+seg[0]
        for s in seg[1:]:w+=v.pop(0)+s
        if end:w+=v.pop(0)
        g=int(core.wdf(core.enc(w),0,len(w),DF))
        if g>best[0]:best=(g,w)
    return best
def init(vd):
    global DF;DF=np.load(vd+'/df.npy',mmap_mode='r')
def work(f):
    D=[];B=[];M=[];out=np.zeros((3000000,5),np.int64);rn=random.Random(7)
    for b in fl.books(f):
        t='\n'.join(b.L).lower();P={}
        for m in DOT.finditer(t):
            w=m.group();seg=[s for s in SP.split(w) if s];c=''.join(seg)
            if not 4<=len(c)<=12 or len(seg)<2 or set(c)<=set('iuxlcdmj') or sum(z in VO for z in c)>0 or not c.isascii() or len(set(c))<3:continue
            st=bool(SP.match(w));en=bool(SP.search(w[-1]));n=b.line(m.start())
            for kd in('dots','ctl dots'):
                s=seg
                if kd!='dots':
                    q=list(c)
                    for _ in range(9):
                        rn.shuffle(q)
                        if ''.join(q)!=c:break
                    s=[];i=0
                    for z in seg:s.append(''.join(q[i:i+len(z)]));i+=len(z)
                g,h=max((dotword(s,a,e) for a in{False,st} for e in{False,en}))
                if g>=100:P.setdefault((kd,b.PG[n]),[]).append((math.log10(g)*(len(c)-2),n,w+'>'+h))
        for (kd,pg),q in P.items():D.append((round(sum(z[0] for z in q),1),len(q),kd,*b.head(),pg,q[0][1],' '.join(z[2] for z in q[:12])))
        for m in BARE.finditer(t):
            w=m.group().split()
            if len(set(w))<3 or any(set(z)<=set('ixlcdm') for z in w) or len(set(''.join(w)))<7:continue
            n=b.line(m.start());B.append((len(w),len(w),'bare',*b.head(),b.PG[n],n,b.L[n][:200]))
        c=scan(b.x,DF,TB,out)
        if c:
            P={};ln=np.searchsorted(b.ls,out[:c,0],'right')-1
            for (i,j,s,g,u),n in zip(out[:c].tolist(),ln.tolist()):P.setdefault((s,b.PG[n]),{}).setdefault(t[i:j],((j-i-3)*math.log10(g/(u+1)),n,g))
            for (s,pg),q in P.items():
                w=sum(z[0] for z in q.values())
                if len(q)>=3 and w>=14 or w>=16:M.append((round(w,1),len(q),NM[s],*b.head(),pg,min(z[1] for z in q.values()),' '.join(f'{k}({z[2]})' for k,z in list(q.items())[:14])))
    return [(0,)+r for r in D]+[(1,)+r for r in B]+[(2,)+r for r in M]
if __name__=='__main__':
    d,v,o,n=sys.argv[1:5];fl.run(work,d,n,o+'.all',init=init,args=(v,))
    R=[l.rstrip('\n').split('\t') for l in open(o+'.all',encoding='utf8')]
    for k,e in enumerate(('dots','bare','maps')):
        q=sorted((r[1:] for r in R if r[0]==str(k)),key=lambda r:-float(r[0]));open(f'{o}.{e}.tsv','w',encoding='utf8',newline='\n').writelines('\t'.join(r)+'\n' for r in q)
        for s in dict.fromkeys(r[2] for r in q):z=[float(r[0]) for r in q if r[2]==s];print(e,s,len(z),{t:sum(a>=t for a in z) for t in(6,10,14,20,30,45)})
