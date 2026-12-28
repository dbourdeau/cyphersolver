import sys,re,random,subprocess
# run.py key.tsv transcription clear.txt scorebin
key={}
for l in open(sys.argv[1],encoding="utf8").read().split("\n")[1:]:
    if l.strip(): p=l.split("\t"); key[p[0]]=p[2].strip()
key.pop("hmom",None)
clear=re.sub("[^a-z]","",open(sys.argv[3],encoding="utf8").read().lower().replace("v","u").replace("j","i").replace("y","i"))
open(sys.argv[3]+".norm","w").write(clear)
toks=[]; unk=[]
for l in open(sys.argv[2],encoding="utf8"):
    l=re.sub(r"^\s*L\d+[:.]?\s*","",l); l=re.sub("/[^/]*/"," ",l); l=re.sub(r"\?\([^)]*\)","?",l)
    for t in l.split():
        (toks if t in key else unk).append(t)
letters=[k for k in key if len(key[k])==1]
def dec(k): return "".join(k[t] for t in toks)
S=[dec(key)]; rnd=random.Random(1513)
for i in range(200):
    v=[key[k] for k in letters]; rnd.shuffle(v); k=dict(key); k.update(zip(letters,v)); S.append(dec(k))
out=subprocess.run([sys.argv[4],sys.argv[3]+".norm"],input="\n".join(S)+"\n",capture_output=True,text=True).stdout.split("\n")
r=[float(o.split()[0]) for o in out if o]; c=sorted(r[1:])
print("signs",len(toks),"unmapped",len(unk),sorted(set(unk))[:20]); print("true",r[0],"letters",out[0].split()[1],"best control",c[-1],"mean",sum(c)/len(c))
print("PASS" if r[0]>=.85 and r[0]>=c[-1]+.30 else "FAIL")

