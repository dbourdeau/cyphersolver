# Full local alignment (Smith-Waterman, word level, fuzzy word equality) of each Gerlach page
# against a leaf range of the Figulus 1608 OCR.  Scores: match +2, mismatch -1, gap -1.
# usage: align2.py <reading.md | gerlach_pages.json> <fig_leaves.json> <out.json> <reading|raw> <range name=lo-hi> [...]
import re,sys,json,unicodedata,collections
import numpy as np
THR=10; WIN=1500
def norm(w):
    w=w.lower().replace("ſ","s").replace("ß","ss").replace("æ","ae").replace("œ","oe").replace("ꝛ","r")
    w="".join(c for c in unicodedata.normalize("NFKD",w) if not unicodedata.combining(c))
    w=re.sub(r"[^a-z]","",w)
    w=w.replace("v","u").replace("j","i").replace("y","i")
    w=w.replace("tz","z").replace("ck","k").replace("dt","t").replace("h","")
    return re.sub(r"(.)\1+",r"\1",w)
def ed(a,b,mx):
    if abs(len(a)-len(b))>mx: return mx+1
    prev=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        cur=[i]
        for j,cb in enumerate(b,1): cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(ca!=cb)))
        prev=cur
    return prev[-1]
def d1(w): return {w[:i]+w[i+1:] for i in range(len(w))}
def nb(w):
    s={w}|d1(w)
    if len(w)>=8:
        for x in list(d1(w)): s|=d1(x)
    return s
def load_reading(p):
    pages=collections.OrderedDict(); cur=None
    for ln in open(p,encoding="utf-8"):
        m=re.match(r"^## p\.\s?(.+?)\s*$",ln)
        if m: cur="p."+m.group(1); pages.setdefault(cur,[]); continue
        if ln.startswith("#"): cur=None; continue
        m=re.match(r"^`?\s*(\d+a?)\.(\d+)`?\s+(.*)$",ln)
        if m and cur:
            t=m.group(3); t=re.sub(r"\{clear\}","",t); t=re.sub(r"[⟨⟩{}¹²³⁴⁵⁶⁷⁸⁹⁰*`]","",t); t=t.replace("[?]"," ")
            pages[cur].append(t)
    return pages
def load_raw(p):
    pages=collections.OrderedDict()
    for b,pg,lines in json.load(open(p)):
        buf=""
        for l in lines:
            l=re.sub(r"<[^>]*>","",l)
            if l.endswith("="): buf+=l[:-1]
            else: buf+=l+" "
        buf=re.sub(r"\[[^\]]*\]"," ",buf); buf=re.sub(r"[;.{}]"," ",buf).replace("?","")
        pages[pg]=[buf]
    return pages
def load_fig(p,lo,hi):
    W=[];Lf=[]
    for d in json.load(open(p)):
        if not(lo<=d["leaf"]<=hi): continue
        carry=""
        for ln in d["lines"]:
            ws=ln.split()
            for k,w in enumerate(ws):
                if carry: w=carry+w; carry=""
                if k==len(ws)-1 and re.search(r"[⸗=\-·]$",w) and len(w)>1: carry=w[:-1]; continue
                W.append(w);Lf.append(d["leaf"])
        if carry: W.append(carry);Lf.append(d["leaf"])
    N=[norm(w) for w in W]; keep=[i for i,n in enumerate(N) if n]
    return [W[i] for i in keep],[N[i] for i in keep],[Lf[i] for i in keep]
mode=sys.argv[4]
G=load_reading(sys.argv[1]) if mode=="reading" else load_raw(sys.argv[1])
ranges=[]
for a in sys.argv[5:]:
    nm,r=a.split("=");lo,hi=r.split("-");ranges.append((nm,int(lo),int(hi)))
res=collections.OrderedDict()
for nm,lo,hi in ranges:
    FW,FN,FL=load_fig(sys.argv[2],lo,hi)
    vocab=sorted(set(FN)); vid={w:i for i,w in enumerate(vocab)}
    Fid=np.array([vid[w] for w in FN]); m=len(FN)
    idx=collections.defaultdict(set)
    for w in vocab:
        if len(w)>=4:
            for v in nb(w): idx[v].add(w)
    cache={}
    def matches(g):
        if g in cache: return cache[g]
        s=set()
        if g in vid: s.add(vid[g])
        if len(g)>=4:
            cand=set()
            for v in nb(g): cand|=idx.get(v,set())
            for c in cand:
                mn=min(len(g),len(c)); mx=2 if mn>=8 else 1
                if mn>=4 and ed(g,c,mx)<=mx: s.add(vid[c])
        cache[g]=np.isin(Fid,np.array(sorted(s),dtype=int)) if s else np.zeros(m,bool)
        return cache[g]
    ar=np.arange(m+1)
    print("##",nm,"leaves",lo,hi,"words",m,flush=True)
    for pg,lines in G.items():
        go=" ".join(lines).split(); gn=[norm(w) for w in go]; k=[i for i,w in enumerate(gn) if w]; go=[go[i] for i in k]; gn=[gn[i] for i in k]
        if len(gn)<10: continue
        n=len(gn); M=np.zeros((n,m),bool)
        for i in range(n): M[i]=matches(gn[i])
        segs=[]; gfree=np.ones(n,bool); ffree=np.ones(m,bool); centre=None
        for it in range(8):
            H=np.zeros((n+1,m+1),dtype=np.int32)
            for i in range(1,n+1):
                mk=M[i-1]&ffree if gfree[i-1] else np.zeros(m,bool)
                s_=np.where(mk,2,-1)
                if not gfree[i-1]: s_=np.full(m,-50)
                T=np.zeros(m+1,dtype=np.int32)
                T[1:]=np.maximum(0,np.maximum(H[i-1,:-1]+s_,H[i-1,1:]-1))
                if not gfree[i-1]: T[:]=0
                H[i]=np.maximum.accumulate(T+ar)-ar
            if centre is not None:
                lo_=max(0,centre-WIN); hi_=min(m,centre+WIN); H[:,:lo_+1]=np.minimum(H[:,:lo_+1],0) if False else H[:,:lo_+1]
                Hm=H.copy(); Hm[:,:lo_]=0; Hm[:,hi_:]=0
            else: Hm=H
            fl=int(Hm.argmax()); i,j=divmod(fl,m+1); sc=int(Hm[i,j])
            if sc<THR and it>0: break
            pairs=[]
            while i>0 and j>0 and H[i,j]>0:
                ok=M[i-1,j-1] and ffree[j-1] and gfree[i-1]
                s2=2 if ok else -1
                if H[i,j]==H[i-1,j-1]+s2:
                    if ok: pairs.append((i-1,j-1))
                    i-=1;j-=1
                elif H[i,j]==H[i-1,j]-1: i-=1
                else: j-=1
            pairs=pairs[::-1]
            if not pairs: break
            segs.append((sc,pairs))
            gfree[pairs[0][0]:pairs[-1][0]+1]=False; ffree[pairs[0][1]:pairs[-1][1]+1]=False
            if centre is None: centre=(pairs[0][1]+pairs[-1][1])//2
            if sc<THR: break
        sc,pairs=segs[0] if segs else (0,[])
        good=[sg for sg in segs if sg[0]>=THR]
        allp=sorted(p for sg in good for p in sg[1])
        # order check: number of matched pairs that are in increasing F order when sorted by G (longest increasing subsequence)
        import bisect
        tails=[]
        for a,b in allp:
            k_=bisect.bisect_left(tails,b)
            if k_==len(tails): tails.append(b)
            else: tails[k_]=b
        mxr=cur=0; last=None
        for a,b in pairs:
            cur=cur+1 if last and a==last[0]+1 and b==last[1]+1 else 1
            mxr=max(mxr,cur); last=(a,b)
        r={"words":n,"score":sc,"common":len(pairs),"segments":len(good),"chain_common":len(allp),"chain_inorder":len(tails),
           "content_words":sum(1 for w in gn if len(w)>=5),"chain_content":sum(1 for a,b in allp if len(gn[a])>=5),"longest_run":mxr,
           "fpos":[allp[0][1],allp[-1][1]] if allp else ([pairs[0][1],pairs[-1][1]] if pairs else None),
           "leaf":sorted(set(FL[b] for a,b in (allp or pairs))),
           "pairs":" | ".join(" ".join(go[a]+"="+FW[b] for a,b in sg[1]) for sg in (good or segs[:1]))}
        res.setdefault(pg,{})[nm]=r
        print(pg,n,"|",nm,"best",sc,"segs",r["segments"],"chain",r["chain_common"],"inorder",r["chain_inorder"],"content",r["chain_content"],"/",r["content_words"],"run",mxr,"leaf",r["leaf"],"fpos",r["fpos"],flush=True)
json.dump(res,open(sys.argv[3],"w"),ensure_ascii=False,indent=1)
