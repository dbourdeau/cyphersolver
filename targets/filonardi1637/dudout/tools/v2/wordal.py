# montre les jetons alignés sur chaque occurrence d'un mot
import sys,json,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import pairs_construction
AL=json.load(open(sys.argv[1])); w=sys.argv[2]
for name,C,P,mode in pairs_construction():
    if name not in AL: continue
    al=AL[name]; j=0; spans=[]
    for t,c in al:
        L=len(c) if c not in('#','#END') else 0
        spans.append((j,j+L,t,c)); j+=L
    for m in re.finditer(w,P):
        a,b=m.start(),m.end()
        tk=[f'{t}={c}' for (x,y,t,c) in spans if y>a-3 and x<b+3]
        print(name,P[max(0,a-8):b+8],' :: ',' '.join(tk))
