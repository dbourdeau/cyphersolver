"""split2.py RECORD OUTDIR: lot 2, one file per despatch; replacement groups written above a struck group go to their place."""
import sys,re
N={'s377L':'50x','s378R':'50','s380R':'51','s385R':'52','s388R':'53','s392R':'54','s396R':'55','s399R':'56','s404R':'57','s412R':'59','s416R':'61','s420R':'63'}
INS={'s380R17':(11,'2176 1435'),'s386R12':(7,'317')}
D={};c=None
for l in open(sys.argv[1],encoding='utf-8'):
    l=l.rstrip('\n'); m=re.match(r'# HEADER (s\d+[LR])',l)
    if m: c=N[m[1]]; D[c]=[]
    if not l.strip(): continue
    t=l.split()
    if re.match(r's\d+[LR]\d\di$',t[0]): l='# moved to its place: '+l
    elif t[0] in INS: p,g=INS[t[0]]; l=' '.join(t[:p+1]+[g]+t[p+1:])
    D[c].append(l)
for k,v in D.items():
    n=sum(1 for l in v if l[0]=='s' and 'CW ' not in l for x in re.sub(r'\{[^}]*\}','',l).split()[1:]); print(k,n)
    open(f'{sys.argv[2]}/CIPHER_No{k}.txt','w',encoding='utf-8').write('\n'.join(v)+'\n')
