import re,csv,sys,collections
k={r[0]:r for r in list(csv.reader(open(sys.argv[1],encoding="utf-8"),delimiter="\t"))[1:]}
d=collections.OrderedDict()
for p in sys.argv[2:]:
    im=re.search(r"image(\d+)",p)[1]
    t="".join(l for l in open(p,encoding="utf-8") if l[0]!="#")
    t=re.sub(r"\[:\*.*?:\]"," ",t,flags=re.S)
    for m in re.finditer(r"([A-Za-z]?\.?\d+(?:[=_]\d)?)\{([^}]*)\}",t):
        d.setdefault(m[1].replace(".",""),collections.Counter())[(m[2],im)]+=1
def key(g):
    m=re.search(r"\d+",g); return (g[0].isalpha(),int(m[0]),g)
for g in sorted(d,key=key):
    b=re.split("[=_]",g)[0]; r=k.get(g) or k.get(b)
    print(g,"|"," ; ".join(f"{a} ({i})"+(f"x{n}" if n>1 else "") for (a,i),n in d[g].items()),"|",(r[0]+" "+r[1]+" "+r[2]) if r else "NEW")
