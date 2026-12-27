import re,sys,collections
sys.stdout.reconfigure(encoding='utf8')
R=[]
for l in open(sys.argv[1],encoding='utf8',errors='replace'):
    m=re.match(r'## (\S+) (\S+) = (\S+) (\d+) \| (\S+) \| (.*)',l)
    if m: R.append(m.groups())
C=collections.Counter(r[4] for r in R); seen=set(); n=0
for s,o,d,c,f,ctx in sorted(R,key=lambda r:(r[0],-int(r[3]))):
    c=int(c); w=o.lower()
    if C[f]>60 or re.search('[A-Z]',o[1:]) or re.search(r'(.)\1\1',w) : continue
    if s=='vowel-1' and (len(w)<6 or c<25): continue
    if s=='vowel+1' and not((len(w)>=6 and c>=6) or c>=60): continue
    if s=='vowel+1' and len(w)<=6 and sum(a!=b for a,b in zip(w,d))<3 and re.search('[aeiou]',w): continue
    if s=='reversed' and len(w)<8: continue
    k=(o,ctx[100:160]); 
    if k in seen: continue
    seen.add(k); n+=1; print(s,o,'=',d,c,'|',f[:32],'|',ctx[70:235])
print(n)
