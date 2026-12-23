import sys
def cle(p):
    k={}
    for l in open(p,encoding="utf-8"):
        l=l.rstrip("\n")
        if l and l[0]!="#":
            a=l.split("\t"); k[a[0]]=a[1]
    return k
def lignes(p):
    return [(l.split("\t")[0],l.rstrip("\n").split("\t")[1].split()) for l in open(p,encoding="utf-8") if "\t" in l and l[0]!="#"]
if __name__=="__main__":
    k=cle(sys.argv[1])
    for i,t in lignes(sys.argv[2]): print(i,"".join(k[x.strip("?")] if x.strip("?") in k else "["+x+"]" for x in t))
