import re,sys,difflib,unicodedata,json
from pathlib import Path
D=str(Path(__file__).resolve().parent)+"/"   # the v2/ folder
def load(f):
    lots={};cur=None
    for l in open(D+f,encoding="utf-8").read().split("\n"):
        if l.startswith("#####"): cur=l.split()[1]; lots[cur]=[]; continue
        if l.startswith("===") or l.startswith("NOTE") or not l.strip(): continue
        if l.startswith("="): continue   # ligne de recouvrement : on garde la version de la bande précédente
        lots[cur].append(l)
    return lots
def clean(l):
    l=re.sub(r"\[biffé:[^\]]*\]","",l); l=re.sub(r"\[marge:[^\]]*\]\s*[A-C]?\.?","",l); l=l.replace("[marge:]","")
    l=re.sub(r"\[marge:\s*[^\]]*\]","",l)
    l=re.sub(r"\[\^([^\]]*)\]",r"\1",l)
    l=re.sub(r"‹…\??›","",l); l=re.sub(r"‹([^›]*?)\??›",r"\1",l)
    l=l.replace("‹","").replace("›","")
    return l
MAP={"ß":"ss","ſ":"s","ä":"a","ö":"o","ü":"u","ÿ":"y","å":"a"}
def norm(w):
    w=w.lower()
    w=unicodedata.normalize("NFC",w)
    for a,b in MAP.items(): w=w.replace(a,b)
    w=unicodedata.normalize("NFD",w); w="".join(c for c in w if not unicodedata.combining(c))
    w=w.replace("v","u").replace("j","i").replace("y","i")
    return re.sub(r"[^a-z]","",w)
def words(lines):
    out=[]
    for l in lines:
        for t in clean(l).split():
            n=norm(t)
            if n: out.append((t,n))
    return out
def ratio(a,b):
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    m=sum(x.size for x in sm.get_matching_blocks())
    return 2*m/(len(a)+len(b)) if a or b else 1.0, m, sm
r5=load("LECTEUR-R5.txt"); r6=load("LECTEUR-R6.txt")
tot={"wm":0,"wn":0,"cm":0,"cn":0}; res={}; cons={}; skel={}
for lot in ["L1","L2","L3","L4"]:
    w5=words(r5[lot]); w6=words(r6[lot])
    rw,mw,smw=ratio([n for _,n in w5],[n for _,n in w6])
    c5="".join(n for _,n in w5); c6="".join(n for _,n in w6)
    rc,mc,smc=ratio(c5,c6)
    res[lot]=dict(mots_R5=len(w5),mots_R6=len(w6),accord_mots=round(rw,3),lettres_R5=len(c5),lettres_R6=len(c6),accord_lettres=round(rc,3))
    tot["wm"]+=mw;tot["wn"]+=len(w5)+len(w6);tot["cm"]+=mc;tot["cn"]+=len(c5)+len(c6)
    # consensus mots
    out=[]
    for tag,i1,i2,j1,j2 in smw.get_opcodes():
        if tag=="equal": out+= [w5[i][0] for i in range(i1,i2)]
        else:
            a=" ".join(w5[i][0] for i in range(i1,i2)); b=" ".join(w6[j][0] for j in range(j1,j2))
            out.append("{"+a+"|"+b+"}")
    cons[lot]=" ".join(out)
    skel[lot]="".join(c5[b.a:b.a+b.size] for b in smc.get_matching_blocks())
res["TOTAL"]=dict(accord_mots=round(2*tot["wm"]/tot["wn"],3),accord_lettres=round(2*tot["cm"]/tot["cn"],3))
open(D+"ACCORD-R5-R6.json","w",encoding="utf-8").write(json.dumps(res,indent=1,ensure_ascii=False))
with open(D+"CONSENSUS-TRANSLAT.txt","w",encoding="utf-8") as f:
    f.write("# Consensus R5/R6 (V2). Mots concordants gardés ; désaccords {R5|R6} gardés. Lignes de recouvrement ôtées (version de la bande précédente), ‹…› ôté.\n")
    for lot in cons: f.write(f"##### {lot}\n{cons[lot]}\n")
with open(D+"CONSENSUS-SQUELETTE.txt","w",encoding="utf-8") as f:
    f.write("# Squelette (lettres normalisées concordantes entre R5 et R6, blocs difflib autojunk=False), par lot\n")
    for lot in skel: f.write(f"{lot}\t{skel[lot]}\n")
print(json.dumps(res,indent=1))
print({k:len(v) for k,v in skel.items()})
