"""big.py: every print text on disk (Official Records armies 191 scans, navies, Collected Works and other books) searched for a list of word sequences.
best(Q) -> {id: [(share of the words found in order, file, position, printed words)]}, best place in each file."""
import re,glob,os,collections,difflib,pickle,sys
R2='output/cipher_no10_2026-12-22/round2/'
norm=lambda s:re.findall(r"[a-z0-9]+",re.sub(r'(\w)-\s+(?=[a-z])',r'\1',s).lower())
def files():
    F=[f for f in dict.fromkeys(open(R2+'or_files.txt').read().split()) if not re.search('mmoir|sbornik|cornell|_xlv1_',f)]
    F+=sorted(glob.glob('sources/raw/mining_2026-11-14/ocr/or_navies/*.txt'))
    F+=[f for f in glob.glob('sources/raw/lincoln_private_2026-12-21/books/*.txt')+glob.glob('sources/raw/cipher_no10_2026-12-22/print/*.txt')+['sources/raw/mcclellan_route1861_check_2026-12-22/mcclellansownsto00mccl.txt'] if 'rebellion' not in f]
    F+=glob.glob('sources/raw/mcclellan_c10_1862_2026-12-22/print/*.txt')
    s=set();o=[]
    for f in F:
        k=(os.path.getsize(f),os.path.basename(f)[:20])
        if os.path.exists(f) and k not in s: s.add(k); o.append(f)
    return o
def one(a):
    f,Q=a; want=collections.defaultdict(list)
    for q,w in Q.items():
        for i in range(len(w)-2): want[(w[i],w[i+1],w[i+2])].append((q,i))
    t=norm(open(f,errors='ignore').read()); hit=collections.Counter(); loc=collections.defaultdict(list)
    for j in range(len(t)-2):
        g=(t[j],t[j+1],t[j+2])
        if g in want: loc[g].append(j)
    for g,ps in loc.items():
        if len(ps)>60: continue
        wt=3/(1+len(ps)**.5)
        for q,i in want[g]:
            for j in ps: hit[(q,(j-i)//25)]+=wt
    per=collections.defaultdict(list)
    for (q,b),n in hit.items(): per[q].append((n+hit.get((q,b+1),0),b))
    out={}
    for q,L in per.items():
        w=Q[q]; bs=[]
        for n,b in sorted(L,reverse=True)[:5]:
            a0=max(0,b*25-70); win=t[a0:a0+70+len(w)+140]
            m=[x for x in difflib.SequenceMatcher(None,w,win,autojunk=False).get_matching_blocks() if x.size>=2]
            bs.append((round(sum(x.size for x in m)/len(w),3),f,a0,win))
        out[q]=max(bs,key=lambda x:x[0])
    return out
def best(Q,min_=.0,procs=12):
    from multiprocessing import Pool
    res=collections.defaultdict(list)
    with Pool(procs) as p:
        for o in p.imap_unordered(one,[(f,Q) for f in files()]):
            for q,x in o.items():
                if x[0]>=min_: res[q].append(x)
    for q in res: res[q].sort(key=lambda x:-x[0])
    return res
