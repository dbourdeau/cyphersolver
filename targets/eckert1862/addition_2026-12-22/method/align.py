"""align.py: finds the printed text of a ledger telegram in the Official Records and pairs the words.
find(words) -> (score, volume, start, window). pairs(words, window) -> [(ledger phrase, printed phrase)]. No meanings are assumed."""
import re,glob,os,collections,difflib,pickle
A='sources/raw/'
F=['mcclellan_c10_1862_2026-12-22/print/','cipher_no10_2026-12-22/print/']
X=['eckert_dana_2026-12-21/print/warofrebellion'+v+'.txt' for v in ('012502rootrich','012901rootrich','013004rootrich','013103rootrich','013101rootrich','303unit','312unit','013202rootrich','013404rootrich','013702rootrich','013902rootrich','013903rootrich','014003rootrich','014102rootrich','014302rootrich','0401rootrich')]
X+=['lincoln_private_2026-12-21/books/gut3253_writings_lapsley.txt']
X+=['kenburns_figures_2026-12-22/ia/warofrebellion'+v+'.txt' for v in ('191unit','18unit','05unit','122unit_0','512unit','012501rootrich','012701rootrich')]
X+=['../output/dana_check_2026-12-21/or_text/warofrebellion'+v+'.txt' for v in ('0208rootrich','014103rootrich','4189unit','0153rootrich')]
X+=['../sources/raw/auction_leads_2026-11-14/OR_ser1_vol7/warofrebellion521unit_djvu.txt']
norm=lambda s:re.findall(r"[a-z0-9]+",re.sub(r'(\w)-\s+(?=[a-z])',r'\1',s).lower())
_c=None
def corpus():
    global _c
    if _c: return _c
    T={}
    for d in F:
        for f in sorted(glob.glob(A+d+'*.txt')): T[os.path.basename(f)[14:-4]]=norm(open(f,errors='ignore').read())
    for x in X:
        k=os.path.basename(x)[14:-4]
        if k not in T and os.path.exists(A+x.replace('../sources/raw/','').replace('../output/','../../output/')): T[k]=norm(open(A+x.replace('../sources/raw/','').replace('../output/','../../output/'),errors='ignore').read())
    idx=collections.defaultdict(list)
    for v,t in T.items():
        for i in range(len(t)-2): idx[(t[i],t[i+1],t[i+2])].append((v,i))
    _c=(T,idx); return _c
def find(w,top=1):
    T,idx=corpus(); c=collections.Counter()
    for i in range(len(w)-2):
        ps=idx.get((w[i],w[i+1],w[i+2]),())
        if len(ps)<=80:
            wt=3.0/(1+len(ps)**.5)
            for v,j in ps: c[(v,(j-i)//25)]+=wt
    m=collections.Counter()
    for (v,b),n in c.items(): m[(v,b)]=n+c.get((v,b+1),0)
    out=[]
    for (v,b),n in m.most_common(12):
        if any(o[1]==v and abs(o[2]-b*25)<60 for o in out): continue
        a=max(0,b*25-70); win=T[v][a:a+70+len(w)+140]
        sm=difflib.SequenceMatcher(None,w,win,autojunk=False); bl=[x for x in sm.get_matching_blocks() if x.size>=2]
        cov=sum(x.size for x in bl); out.append((round(cov/len(w),3),v,b*25,win,cov))
    out.sort(key=lambda o:-o[0]); return out[:top]
def pairs(w,win):
    ops=difflib.SequenceMatcher(None,w,win,autojunk=False).get_opcodes(); r=[]
    for k,(op,i1,i2,j1,j2) in enumerate(ops):
        if op=='replace' and 0<k<len(ops)-1: r.append((' '.join(w[i1:i2]),' '.join(win[j1:j2])))
        elif op=='delete' and 0<k<len(ops)-1: r.append((' '.join(w[i1:i2]),''))
    return r
