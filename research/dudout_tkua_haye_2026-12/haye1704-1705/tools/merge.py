# merge.py OUT tdirs gdirs : transcription canonique = lecture aveugle ; un groupe douteux (?/~) de l'aveugle est remplacé
# par la lecture de la passe gloses si la ligne a le même nombre de groupes et que la lecture gloses est nette.
import sys,os,re; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from common import *
out_f=sys.argv[1]; td=sys.argv[2].split(','); gd=sys.argv[3].split(',')
def raw_numbers(d):
    out={}
    for f in sorted(glob.glob(f'{SK}/{d}/*.txt')):
        for line in open(f):
            if line.startswith('#') or '\t' not in line: continue
            lid,t=line.rstrip('\n').split('\t',1); out[lid]=[x for x in t.split() if not x.startswith('x:') and x!='#']
    return out
def raw_gloss_numbers(d):
    out={}
    for f in sorted(glob.glob(f'{SK}/{d}/*.txt')):
        for line in open(f):
            if line.startswith('#') or '\t' not in line: continue
            lid,rest=line.rstrip('\n').split('\t',1); cs=[]
            for s in rest.split(' | '):
                s=s.strip()
                if s.startswith('«') or '=' not in s: continue
                cs+= [t for t in s.split('=',1)[0].split() if t!='#']
            out[lid]=cs
    return out
N={};G={}
for d in td: N.update(raw_numbers(d))
for d in gd: G.update(raw_gloss_numbers(d))
lines=[];rep=0;mis=0;same=0
for lid in sorted(N):
    n=N[lid]; g=G.get(lid)
    if g is not None and len(g)==len(n): same+=1
    elif g is not None: mis+=1
    res=[]
    for i,t in enumerate(n):
        x=tok(t)
        if x is None: continue
        if (('?' in t) or t.endswith('~')) and g is not None and len(g)==len(n):
            y=tok(g[i])
            if y and y not in ('X',) and re.fullmatch(r'\d+|L|W',y): x=y; rep+=1
        res.append(x)
    lines.append(lid+'\t'+' '.join(res))
open(out_f,'w').write('\n'.join(lines)+'\n')
print(len(lines),'lignes',sum(len(l.split('\t')[1].split()) for l in lines),'groupes ; remplacés',rep,'; lignes de même longueur',same,'; longueurs différentes',mis)
