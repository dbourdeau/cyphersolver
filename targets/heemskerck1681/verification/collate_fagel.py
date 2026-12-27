"""24 July 1681: the numbers of the Fagel copy printed in heemskerck1681_key.py (T, P2) against transcription.txt. python3 collate_fagel.py <heemskerck1681_key.py> <transcription.txt>"""
import importlib.util,re,sys
s=importlib.util.spec_from_file_location("k",sys.argv[1]);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
am=[]
for l in open(sys.argv[2]):
    if l[:3] in("124","125"): am+=re.sub(r"\{[^}]*\}"," ",l.split("\t")[1]).split()
pos=0;same=tot=0
for w,t in m.T:
    t=t.split();tot+=len(t)
    b=max(((sum(x==y for x,y in zip(t,am[i:i+len(t)])),-i) for i in range(pos,len(am)-len(t)+1)));i=-b[1];same+=b[0];pos=i+len(t) if b[0]>len(t)/2 else pos
    if b[0]<len(t): print("differs:",w,"Fagel"," ".join(t),"| Amsterdam"," ".join(am[i:i+len(t)]))
print("spelled words: identical numbers",same,"of",tot,"in the same order")
print("code words of the Fagel copy found in the Amsterdam copy",sum(c in am for c in m.P2),"of",len(m.P2),"; missing:",[c for c in m.P2 if c not in am])
