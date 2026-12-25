# ADAPTED COPY, NOT HASHED IN THE PROTOCOL (paths and output directory taken from the command line; the logic is unchanged).
# Consensus strict of the two number readers (A, B), AD Isère 1 J 865. Usage (from the target folder):
#   python3 -I -B scripts/consensus_nombres_args.py alignment/frozen/lecteurA_NOMBRES.txt alignment/frozen/lecteurB_NOMBRES.txt <output-dir>
# The original (French comments, paths fixed to lecteurA/, lecteurB/, consensus/) is published unchanged as scripts/consensus_nombres.py; sha256 in alignment/PROVENANCE.md.
import re,sys,json
def lire(p):
    L={}
    for l in open(p,encoding='utf-8'):
        m=re.match(r'^L(\d+)\s*:\s*(.*)$',l.strip())
        if m:
            s=m.group(2).replace('—','').replace('(sans trait)','')
            toks=[t for t in re.split(r'[:\s]+',s) if t]
            L[int(m.group(1))]=toks
    return L
A=lire(sys.argv[1]); B=lire(sys.argv[2]); OUT=sys.argv[3]
import difflib
out=[];stats=dict(lignes=0,accord=0,desaccord=0,incertain=0,total_A=0,total_B=0)
dis=[]
for n in sorted(set(A)|set(B)):
    a=A.get(n,[]);b=B.get(n,[]);stats['total_A']+=len(a);stats['total_B']+=len(b);stats['lignes']+=1
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    cons=[]
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal':
            for t in a[i1:i2]:
                if re.search(r'[?{}|]',t): cons.append('['+t+']'); stats['incertain']+=1
                else: cons.append(t); stats['accord']+=1
        else:
            cons.append('['+'|'.join(a[i1:i2])+'/'+'|'.join(b[j1:j2])+']'); stats['desaccord']+=1
            dis.append((n,tag,' '.join(a[i1:i2]),' '.join(b[j1:j2])))
    out.append(f'L{n} : '+':'.join(cons))
open(OUT+'/consensus-strict.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
open(OUT+'/desaccords.tsv','w',encoding='utf-8').write('ligne\ttype\tA\tB\n'+'\n'.join('\t'.join(map(str,d)) for d in dis)+'\n')
json.dump(stats,open(OUT+'/stats.json','w'),indent=1); print(stats)
