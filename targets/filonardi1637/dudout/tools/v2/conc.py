# concordance d'un motif (chiffres sans 6) dans les paires de construction, contexte clair via alignement
import sys,json,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import pairs_construction
AL=json.load(open(sys.argv[1])); pat=sys.argv[2]
for name,C,P,mode in pairs_construction():
    al=AL[name]; s=''; pos=[]; j=0
    for t,c in al:
        pos.append((len(s),j)); s+=t; j+=len(c) if c not in('#','#END') else 0
    for m in re.finditer('(?='+pat+')',s):
        i=m.start(); jj=[pj for (pi,pj) in pos if pi<=i][-1]
        print(name,i, s[max(0,i-10):i],'['+s[i:i+len(pat)]+']',s[i+len(pat):i+len(pat)+10],' ~ ',P[max(0,jj-12):jj],'|',P[jj:jj+18])
