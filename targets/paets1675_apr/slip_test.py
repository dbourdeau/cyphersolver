"""List every slip as an alignment of figures and expected letters, and ask whether a wrong figure is the right letter's
number in ANOTHER table. Usage: slip_test.py [decryption tsv ...]; without arguments, this letter and then the three letters of paets1673_1674.
The definitions were fixed before the sibling letters were run. Letters the reading supplies are taken as the letters meant."""
import csv,glob,os,re,sys
L="abcdefghilmnopqrstuwxyz"
T={"A":{c:10+i for i,c in enumerate(L)},"B":{**{c:9+i for i,c in enumerate(L) if i},"a":32},"C":{c:33+i for i,c in enumerate(L)},
   "D":{c:77-i for i,c in enumerate(L)},"E":{c:78+i for i,c in enumerate(L)}}
fold=lambda s:re.sub("[^a-z]","",s.lower()).replace("v","u").replace("j","i").replace("k","c")
def align(nums,tab,word):
    """cheapest alignment; ops: ok, sub(n,letter), miss(letter), extra(n)"""
    n,m=len(nums),len(word); INF=9e9
    D=[[INF]*(m+1) for _ in range(n+1)]; D[0][0]=0; B={}
    for i in range(n+1):
        for j in range(m+1):
            for di,dj,c in ((1,1,None),(1,0,1.1),(0,1,1.0)):
                if i>=di and j>=dj and (i or j):
                    k=c if c is not None else (0 if T[tab].get(word[j-1])==nums[i-1] else 1.05)
                    if D[i-di][j-dj]+k<D[i][j]-1e-9: D[i][j]=D[i-di][j-dj]+k; B[i,j]=(di,dj)
    out=[];i,j=n,m
    while i or j:
        di,dj=B[i,j]
        if di and dj:
            if T[tab].get(word[j-1])!=nums[i-1]: out.append(("sub",i-1,nums[i-1],word[j-1]))
        elif di: out.append(("extra",i-1,nums[i-1],""))
        else: out.append(("miss",i,None,word[j-1]))
        i-=di;j-=dj
    return out[::-1]
def onedigit(a,b): return len(str(a))==len(str(b)) and sum(x!=y for x,y in zip(str(a),str(b)))==1
def rows(p):
    out=[]
    for r in csv.DictReader(open(p,encoding="utf-8"),delimiter="\t"):
        if r["kind"]=="word" and "[" in r["reading"]:
            nums=[int(x) for x in r["numbers"].split(",") if x.isdigit()]
            if len(nums)!=len(r["numbers"].split(",")): continue      # lost digits left out
            for op in align(nums,r["table"][0],fold(r["reading"])): out.append((r,r["table"][0],len(nums))+op)
    return out
def analyse(paths,show=True):
    S=[x for p in paths for x in rows(p)]
    subs=[x for x in S if x[3]=="sub"]; hit=0; exp1=exp2=0; probs=[]
    for r,t,n,op,i,f,l in S:
        o=[u for u in "ABCDE" if u!=t and T[u].get(l)==f] if op=="sub" else []
        if show: print("\t".join(map(str,(r["scan"]+r.get("side",""),r["line"],t,r["numbers"],r["reading"],op,f,l,T[t].get(l),"other table: "+"".join(o) if o else ""))))
        if op=="sub":
            hit+=bool(o); right=T[t][l]
            alt=[v for v in T[t].values() if v!=right]; od=[v for v in alt if onedigit(v,right)]
            good={T[u][l] for u in "ABCDE" if u!=t}
            probs.append((sum(v in good for v in alt)/len(alt),sum(v in good for v in od)/len(od)))
    def tail(ps,k):
        d=[1.0]
        for p in ps: d=[(d[i] if i<len(d) else 0)*(1-p)+(d[i-1]*p if i else 0) for i in range(len(d)+1)]
        return sum(d[k:])
    a=[p[0] for p in probs]; b=[p[1] for p in probs]
    print(f"wrong figures {len(subs)}, missing {sum(x[3]=='miss' for x in S)}, extra {sum(x[3]=='extra' for x in S)}")
    print(f"right letter's number in another table: {hit}; expected if any other figure of the table: {sum(a):.2f} (P {tail(a,hit):.2g}); if any one-digit error: {sum(b):.2f} (P {tail(b,hit):.2g})")
    ab=[(t,f-T[t][l]) for r,t,n,op,i,f,l in subs if t in "AB" and abs(f-T[t][l])==1 and l!="a"]
    d=sum((t=="A")==(x==-1) for t,x in ab); print(f"off by one in tables A/B: {len(ab)}, in the direction of the other table {d}")
if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__))
    if sys.argv[1:]: analyse(sys.argv[1:])
    else:
        print("# this letter"); analyse([os.path.join(here,"decryption_1675-04-10.tsv")])
        print("# paets1673_1674"); analyse(sorted(glob.glob(os.path.join(here,"..","paets1673_1674","decryption_*.tsv"))))
