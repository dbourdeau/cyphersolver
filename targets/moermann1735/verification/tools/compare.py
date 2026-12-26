import re,glob,difflib
def t(p):
 s="".join(l for l in open(p,encoding="utf-8") if not l.startswith("#"))
 s=re.sub(r"«[^»]*»"," ",s); s=re.sub(r"\[x:[^\]]*\]|\[x\]"," ",s).replace("[ins:"," ").replace("]"," ").replace("[:*"," ").replace(":"," ")
 s=re.sub(r"([A-Za-z])\. ?(?=\d)",r"\1.",s)
 return s.replace("?","").split()
n=0
for a in sorted(glob.glob("copies/A-*.txt")):
 x,y=t(a),t(a.replace("/A-","/B-")); n+=len(x)
 print(a[-7:-4],len(x),len(y))
 for o,i,j,k,l in difflib.SequenceMatcher(None,x,y,False).get_opcodes():
  if o!="equal": print("   ",x[max(0,i-1):j+1],"|",y[k:l])
print(n)
