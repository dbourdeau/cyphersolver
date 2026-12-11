# shared normalised word 4-grams (exact after normalisation) between Gerlach sections and Figulus tracts, per 1,000 Gerlach words
import json,re,sys,unicodedata,collections
sys.path.insert(0,__file__.rsplit('/',1)[0])
def norm(w):
    w=w.lower().replace("ſ","s").replace("ß","ss").replace("æ","ae").replace("œ","oe").replace("ꝛ","r")
    w="".join(c for c in unicodedata.normalize("NFKD",w) if not unicodedata.combining(c))
    w=re.sub(r"[^a-z]","",w); w=w.replace("v","u").replace("j","i").replace("y","i").replace("tz","z").replace("ck","k").replace("dt","t").replace("h","")
    return re.sub(r"(.)\1+",r"\1",w)
G=json.load(open('gerlach_reading_pages.json')); L=json.load(open('fig_leaves.json'))
def fig(lo,hi):
    W=[]
    for d in L:
        if lo<=d['leaf']<=hi:
            carry=""
            for ln in d['lines']:
                ws=ln.split()
                for k,w in enumerate(ws):
                    if carry: w=carry+w;carry=""
                    if k==len(ws)-1 and re.search(r"[⸗=\-·]$",w) and len(w)>1: carry=w[:-1];continue
                    W.append(w)
    return [n for n in map(norm,W) if n]
def grams(ws,n=4): return [tuple(ws[i:i+n]) for i in range(len(ws)-n+1)]
def pnum(p): return int(re.sub(r"\D","",p.split('.')[1].split()[0]))
secs=[("A pp.20-29",20,29),("B pp.30-38",30,38),("C pp.40-68",40,68),("D pp.69-98",69,98),("D2 pp.99-106",99,106),("E pp.107-178",107,178)]
tr=[("Lull tract 111-139",111,139),("Arcanum multipl. 140-142",140,142),("Xamolxis 72-83",72,83),("Alberto 84-106",84,106),("Part1 12-61",12,61),("LullExtract 64-71",64,71),("Hortulus 146-224",146,224)]
T={nm:(set(grams(fig(lo,hi))),len(fig(lo,hi))) for nm,lo,hi in tr}
print("section | words | "+" | ".join(f"{nm} ({T[nm][1]}w)" for nm,_,_ in tr))
for sn,lo,hi in secs:
    ws=[n for p,ls in G.items() if lo<=pnum(p)<=hi for n in map(norm," ".join(ls).replace("[?]"," ").split()) if n]
    gs=grams(ws); row=[]
    for nm,_,_ in tr:
        c=sum(1 for g in gs if g in T[nm][0]); row.append(f"{c} ({1000*c/len(ws):.1f}/k)")
    print(sn,"|",len(ws),"|"," | ".join(row))
