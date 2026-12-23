# usage : clair_seul.py K T : compare, ligne par ligne, les gloses de K (nombres masques) a celles de T/H, lettres jointes ; et le clair
import sys,os,re,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
def j(s): return ''.join(norm(x) for x in re.sub(r'\[barre:[^\]]*\]|\[[^\]]*\]',' ',s).split()).replace('v','u').replace('?','')
K={};T={}
for r,t in lignes(sys.argv[1]): K[r]=(j(' '.join(re.findall(r'<([^>]*)>',t))),j(re.sub(r'<[^>]*>',' ',t)),t)
for r,t in lignes(sys.argv[2]):
    g=re.sub(r'\{[^}]*\}',' ',t); g=re.sub(r'\[barre:[^\]]*\]','',g)
    T[r]=(j(' '.join(x.split('=')[1] for x in g.split() if '=' in x)),j(re.sub(r'\d','',' '.join(re.findall(r'\{([^}]*)\}',t)))),t)
n=[0,0];d=[0,0];L=[0,0]
for r in T:
    if r not in K: print('ligne absente de K',r); continue
    for i in (0,1):
        a,b=K[r][i],T[r][i]; L[i]+=len(b)
        if not b and not a: continue
        n[i]+=1
        if a!=b:
            ops=[o for o in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes() if o[0]!='equal']
            d[i]+=len(ops)
            if i==0: print(r,'|',a,'|',b)
print('lignes a gloses',n[0],'ecarts',d[0],'lettres',L[0],'; lignes de clair',n[1],'ecarts',d[1],'lettres',L[1])
