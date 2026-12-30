import csv,sys,pathlib
J=pathlib.Path(sys.argv[1])
rd=lambda n:list(csv.DictReader(open(J/n,encoding="utf8"),delimiter="\t",quoting=csv.QUOTE_NONE))
gloss={("f54",4)}  # row index of lequil (0-based), the only hole that passes RULE.md 3
for d in ("f151","f54"):
    w=rd(f"words_{d}.tsv"); dec=[l.rstrip("\n").split("\t") for l in open(J/f"decryption_{d}.txt",encoding="utf8")]
    pages=[]
    for a,b in dec: pages+= [a.split()[0]]*len(b)
    assert "".join(b for a,b in dec)=="".join(x["word"] for x in w)
    p=0; c={}
    for i,x in enumerate(w):
        k=c.setdefault(pages[p],[0,0,0]); k[0]+=1; s=x["hole"]=="" and (d,i) not in gloss; k[1]+=s; k[2]+= s or (d,i) in gloss
        if (d,i) in gloss: print("gloss row",i+2,x["word"])
        if not s and pages[p] in ("151r","54r"): print("hole",pages[p],i+2,x["word"],x["hole"])
        p+=len(x["word"])
    t=[sum(v[j] for v in c.values()) for j in range(3)]
    for a,v in list(c.items())+[("all "+d,t)]: print(a,"words",v[0],"strict",v[1],round(100*v[1]/v[0],2),"with gloss",v[2],round(100*v[2]/v[0],2))
