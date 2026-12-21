import re,random,difflib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent   # targets/adolfjohan1657b/v2/
ROOT=HERE.parent                       # targets/adolfjohan1657b/
D=str(HERE)+"/"
src=open(HERE/"v2agree.py",encoding="utf-8").read().split("r5=load")[0]; exec(src)
key={}
for l in open(ROOT/"key.tsv",encoding="utf-8").read().splitlines()[1:]:   # code, value, type, source
    c,v,t,s=l.split("\t")
    if not c.isdigit(): continue   # omega rows of the merged key.tsv: the measurement took them from CLE-COMPLEMENT-OMEGA.tsv (ASCII "w" codes), not from the #2683 key
    key[c]=None if t=="null" else v.lower()
for l in open(ROOT/"v1"/"CLE-COMPLEMENT-OMEGA.tsv",encoding="utf-8").read().splitlines():
    if l.startswith("#") or l.startswith("code"): continue
    c,v,_=l.split("\t"); key[c]=None if v=="NULL" else v
segs=[]
for l in open(ROOT/"v1"/"TRANSCRIPTION-NOMBRES.tsv",encoding="utf-8").read().splitlines()[1:]:
    d,img,s,toks=l.split("\t")
    if d=="D2": segs.append((s,toks.split(".")))
toks=[t for s,ts in segs for t in ts]
cov=sum(t in key for t in toks)/len(toks)
def dec(k):
    o=""
    for t in toks:
        if t in k:
            if k[t] is not None: o+=k[t]
        else: o+="?"
    return "".join(norm(ch) if ch!="?" else "?" for ch in o)
def score(k,T):
    d=dec(k); sm=difflib.SequenceMatcher(None,d,T,autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks())/len(d)
skel=[l for l in open(HERE/"CONSENSUS-SQUELETTE.txt",encoding="utf-8") if l.startswith("L2")][0].strip().split("\t")[1]
r5=load("LECTEUR-R5.txt")["L2"]; r6=load("LECTEUR-R6.txt")["L2"]
T5="".join(n for _,n in words(r5)); T6="".join(n for _,n in words(r6))
cons=[l for l in open(D+"CONSENSUS-TRANSLAT.txt",encoding="utf-8").read().split("##### ")if l.startswith("L2")][0].split("\n",1)[1]
def cv(pick):
    out=[]
    for tok in re.split(r"(\{[^}]*\})",cons):
        if tok.startswith("{"):
            a,b=tok[1:-1].split("|",1); out.append({"5":a,"6":b,"u":a+" "+b}[pick])
        else: out.append(tok)
    return "".join(n for _,n in words([" ".join(out)]))
refs={"squelette":skel,"consensus_choix_R5":cv("5"),"consensus_choix_R6":cv("6"),"consensus_union":cv("u"),"R5_seul":T5,"R6_seul":T6}
letters=[c for c in key if key[c] is not None]
rng=random.Random(1657); wk=[]
for i in range(200):
    vals=[key[c] for c in letters]; rng.shuffle(vals)
    k2=dict(key); k2.update(dict(zip(letters,vals))); wk.append(k2)
res={"couverture":round(cov,4),"jetons_D2":len(toks),"lettres_dechiffrees":len(dec(key)),"inconnus":sorted({t for t in toks if t not in key})}
for n,T in refs.items():
    w=[score(k,T) for k in wk]
    res[n]={"len_ref":len(T),"accord":round(score(key,T),4),"temoin_max":round(max(w),4),"temoin_moy":round(sum(w)/200,4)}
a=res["squelette"]
res["critere_decisif"]={"couv>=0.85":cov>=0.85,"accord>=0.85":a["accord"]>=0.85,"accord>=temoin+0.30":a["accord"]>=a["temoin_max"]+0.30}
res["critere_atteint"]=all(res["critere_decisif"].values())
print(json.dumps(res,indent=1,ensure_ascii=False)); print("DECHIFFRE:",dec(key)); print("SQUELETTE:",skel)
