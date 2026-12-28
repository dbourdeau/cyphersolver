import re,sys
t=[]
for l in open(sys.argv[1]):
  if re.match(r"\d+:",l):
    t+=re.sub(r"\[.*?\]|\{.*?\}","",l.split(":",1)[1]).split()
k=sorted(set(t),key=lambda x:-t.count(x)); print(len(t),len(k)); print(*[k.index(x) for x in t])
sys.stderr.write(" ".join(k)+"\n")
