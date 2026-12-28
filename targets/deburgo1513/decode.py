import sys,re
# decode.py: writes decryption.txt, the unedited output of a key on the blind copies. Usage: decode.py key.tsv copy...
k={}
for l in open(sys.argv[1],encoding="utf8").read().split("\n")[1:]:
    if l.strip(): p=l.split("\t"); k[p[0]]=p[2].strip()
R=(("?(ttw)","ttw"),("?(qm)","qm"),("?(crossed 8)","X8"),("?(9 with loop)","nine"),("?(q with flag)","qflag"))
for f in sys.argv[2:]:
    print("##",f.split("/")[-1])
    for l in open(f,encoding="utf8"):
        l=l.strip()
        for a,b in R:
            if b in k: l=l.replace(a,b)
        l=re.sub(r"\?\([^)]*\)","?",l); o=[]
        for t in re.findall(r"/[^/]*/|\S+",l):
            v=t if t[0]=="/" or re.match(r"L\d+$",t) else k.get(t,"["+t+"]")
            if v=="(separator)": v="|"
            o.append(v if len(v)==1 else " "+v+" ")
        print(re.sub(" +"," ","".join(o)).strip())
