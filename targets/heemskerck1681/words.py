"""Checks words.txt against key.tsv and transcription.txt, writes the mechanical decode and the counts. Run in this folder: python3 words.py"""
import csv,math,re
K={r["group"]:r for r in csv.DictReader(open("key.tsv"),delimiter="\t")}
G={}
for l in open("transcription.txt"):
    if l[0]=="#": continue
    p,t=l.rstrip("\n").split("\t"); d={"115":"1681-06-27","124":"1681-07-24","125":"1681-07-24"}.get(p[:3],"1681-08-07")
    G.setdefault(d,[]).extend(re.findall(r"[^\s]+",re.sub(r"\{[^}]*\}"," ",t)))
n=lambda s:s.lower().replace("v","u").replace("j","i").replace("_"," ")
tr=lambda a,b:math.floor(1000*a/b)/10
out=[];doc=None;S={}
for l in open("words.txt"):
    if l[0]=="#" and not re.match(r"#\S+:\d",l): continue
    m=re.match(r"\[(.*)\]",l)
    if m: doc=m[1];i=0;S[doc]=[0,0,0];out.append(f"\n[{doc}]");continue
    for w,c in re.findall(r"(\S+):(\d+)(?=\s|$)",l):
        g=G[doc][i:i+int(c)];i+=int(c);dec="".join(K[x.rstrip("?")]["value"] if x.rstrip("?") in K else "·" for x in g)
        if w[0]=="#": S[doc][2]+=1;out.append("⟨"+(" ".join(g) or "lost")+"⟩")
        elif w[0]=="~": S[doc][1]+=1;out.append(f"{{{w[1:]}}}")
        else:
            ending=len(g)>1 and g[0] in K and K[g[0]]["kind"]=="word"
            assert n(dec)==n(w) or ending and n(dec)[:-1]==n(w),(doc,w,dec,g)
            S[doc][0]+=1;out.append(w.replace("_"," "))
    assert i<=len(G[doc])
    if doc: S[doc].append(i)
for d in S: assert S[d][-1]==len(G[d]),(d,S[d][-1],len(G[d]))
for d,(a,b,c,*_) in S.items(): print(d,"groups",len(G[d]),"cipher words",a+b+c,"sure",a,"probable",b,"open",c,"sure share %.1f%%"%tr(a,a+b+c))
open("decryption.txt","w").write("# Decode by key.tsv. {word} = probable, not counted as sure; ⟨groups⟩ = open.\n"+" ".join(out).replace(" \n","\n").strip()+"\n")
