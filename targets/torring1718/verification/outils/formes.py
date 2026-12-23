# usage : formes.py cle Mb3 Mb4 ; X compte comme 8 ou comme 9
import sys,os,re,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
K={l.split('\t')[0] for l in open(sys.argv[1]) if l[0].isdigit()}
def s(f):
    o=[]
    for r,t in lignes(f):
        t=re.sub(r'\[[^\]]*\]',' ',t)
        o+=[(r,x) for x in t.split() if re.fullmatch(r'[0-9X?]+',x)]
    return o
a,b=s(sys.argv[2]),s(sys.argv[3])
p=apparier(a,b,cle=lambda t:t[1])
print('groupes',len(a),len(b),'identiques',len(p))
sm=difflib.SequenceMatcher(None,[x[1] for x in a],[x[1] for x in b],autojunk=False)
for o,i,j,k,l in sm.get_opcodes():
    if o!='equal':print('  ecart',a[i:j],b[k:l])
x=[t[0][1] for t in p if 'X' in t[0][1]]
for d in '89':print('X =',d,':',sum(t.replace('X',d) in K for t in x),'sur',len(x),'dans la cle')
