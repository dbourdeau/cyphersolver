"""recount.py: the table counted anew from proofs.pkl (all prints on disk). Writes recount.tsv (one row a word) and recount_places.tsv (every proof and every contrary place)."""
from proofs import *
B=pickle.load(open(R2+'proofs.pkl','rb')); DP=pickle.load(open(R2+'pages.pkl','rb')); ID=pickle.load(open(R2+'ident.pkl','rb'))
N19={'19-9093-3','19-9220-3','19-9226-2','19-9245-3','19-9291-1','19-8899-2'}
FALSE={'16-8301-2','22-6131-2','22-6055-2','16-8144-2'}   # chance matches of short telegrams, read by eye
LATE={'16-8197-2','16-8234-3','16-8236-1','16-8251-1','22-6013-2','22-6069-3','22-5963-1'}   # found in print only after decoding, read by eye in the first round
def places(i):
    r=[x for x in B.get(('r',i),[]) if x[0]>=.35]; d=[x for x in B.get(('d',i),[]) if x[0]>=(.3 if i in LATE else .5)]
    return [] if i in FALSE else (r+[x for x in d if not any(x[1]==y[1] and abs(x[2]-y[2])<80 for y in r)])
_t={}
def page(f,pos):
    s,C,W=DP.get(f,(0,[],0))
    if not C: return ''
    if f not in _t: _t[f]=len(norm(open(f,errors='ignore').read()))
    w=pos*W/_t[f]; k=bisect.bisect([x[1] for x in C],w+60); 
    if k==0: return C[0][0]
    a=C[k-1]; b=C[k] if k<len(C) else None
    return a[0] if not b or b[0]-a[0]==1 else a[0]+min(b[0]-a[0]-1,round((w-a[1])/((b[1]-a[1])/(b[0]-a[0]))-.3))
def vol(f):
    k=ID.get(f)
    if not k: return f.split('/')[-1][:-4]
    from coverage import STR
    return f"OR {k[0]}/{k[1]}"+(f"/{k[2]}" if STR.get(k[0],{}).get(k[1],1)>1 else '')
ids=[i for i in IDS if i[:2]!='19' or i in N19]
P={i:places(i) for i in ids}; found=[i for i in ids if P[i]]
# same telegram?
par={i:i for i in found}
def root(i):
    while par[i]!=i: i=par[i]
    return i
W={i:align.norm(TT[i]['text']) for i in found}
def same(a,b):
    for x in P[a]:
        for y in P[b]:
            if x[1]==y[1] and abs(x[2]-y[2])<=80 and difflib.SequenceMatcher(None,W[a],W[b],autojunk=False).quick_ratio()>.5: return True
    if min(len(W[a]),len(W[b]))/max(len(W[a]),len(W[b]))<.4: return False
    m=sum(x.size for x in difflib.SequenceMatcher(None,W[a],W[b],autojunk=False).get_matching_blocks() if x.size>=2)
    return m>=.45*min(len(W[a]),len(W[b]))
for n,a in enumerate(found):
    for b in found[:n]:
        if root(a)!=root(b) and same(a,b): par[root(a)]=root(b)
if __name__=='__main__':
    PR=collections.defaultdict(dict); AG=collections.defaultdict(dict); rows=[]
    for i in found:
        w=W[i]; S=[(x,segs(w,x[3])) for x in P[i]]
        for p,x in enumerate(w):
            b=base(x)
            if b not in MEAN: continue
            hit=None; ag=None
            for (sc,f,pos,win),s in S:
                if s[p] is None or s[p][0]=='same': continue
                if RX[b].search(s[p][1]): hit=(sc,f,pos,s[p]); break
                if s[p][0]=='mid' and s[p][1] and not ag: ag=(sc,f,pos,s[p])
            if hit:
                PR[b].setdefault(root(i),[]).append((i,hit)); rows.append((b,'proof',i,vol(hit[1]),page(hit[1],hit[2]+70),hit[3][0],' '.join(w[max(0,p-3):p+4]),hit[3][1][:110]))
            elif ag: AG[b].setdefault(root(i),[]).append(i); rows.append((b,'against',i,vol(ag[1]),page(ag[1],ag[2]+70),'mid',' '.join(w[max(0,p-3):p+4]),ag[3][1][:110]))
    csv.writer(open(R2+'recount_places.tsv','w'),delimiter='\t',lineterminator='\n').writerows([('word','kind','telegram','print','page','where','ledger','printed')]+rows)
    old={r['word']:r for r in csv.DictReader(open(O+'no10_table_final.tsv'),delimiter='\t')}
    pickle.dump((dict(PR),dict(AG)),open(R2+'recount.pkl','wb'))
    print('telegrams',len(ids),'found in print',len(found),'independent',len({root(i) for i in found}))
    for b in sorted(old):
        o=int(old[b]['independent_telegrams']); n=len(PR.get(b,{}))
        if (min(o,2)!=min(n,2)): print(b,old[b]['meaning'],'|',o,'->',n,'|',[(x[0][0],vol(x[0][1][1]),page(x[0][1][1],x[0][1][2]+70),x[0][1][3][0],x[0][1][3][1][:90]) for x in PR.get(b,{}).values()][:3])
    print('--- MEAN words not in table:',[b for b in PR if b not in old])
