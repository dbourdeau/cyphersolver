"""masque.py KEY OUT SIGNS... : fiches à places masquées. Vise gq et xc ; trois leurres par place, tirés d'autres signes (graine fixe).
OUT_fiches.txt va aux juges (aucun nom de signe) ; OUT_corrige.tsv reste fermé jusqu'à la fin des deux jugements."""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tables5, tables as T, measure_2025 as M
K=M.load_key(sys.argv[1]); B={k:M.clean(v.strip('()').split('|')[0]) for k,v in T.B.items()}; g=random.Random(20261225); P=[]; F=[]
for p in sys.argv[3:]:
    e=os.path.join(os.path.dirname(p),'exclure.txt'); ex=set(open(e).read().split()) if os.path.exists(e) else set()
    F.append([(os.path.basename(p)[:5],l.split()[0],t) for l in open(p,encoding='utf-8') if l.strip() and l[0]!='#' and l.split()[0] not in ex for t in l.split()[1:]])
L=('gl','g9','ql','qp','qq','OO','X','xl','B=','a0','z')
for f,s in enumerate(F):
    P+=[(f,i) for i,x in enumerate(s) if x[2] in('gq','xc')]
D=[(f,i) for f,s in enumerate(F) for i,x in enumerate(s) if x[2] in L]; g.shuffle(D); P+=D[:3*len(P)]; g.shuffle(P)
def sh(t):
    u=t.rstrip('?')
    if u in T.NULLS or u.startswith('{') or u in('}','^[','^]'): return ''
    if u.startswith('='): return ' '+u[1:]+' '
    if u.startswith('['): return '…'
    return B[u] if u in B else ' '+(K[u] if u in K else '<?>')+' '
with open(sys.argv[2]+'_fiches.txt','w',encoding='utf-8') as a, open(sys.argv[2]+'_corrige.tsv','w',encoding='utf-8') as b:
    for n,(f,i) in enumerate(P,1):
        s=F[f]; c=' '.join((''.join(sh(x[2]) for x in s[max(0,i-22):i])+'_'+''.join(sh(x[2]) for x in s[i+1:i+23])).split())
        a.write('%03d  %s\n'%(n,c)); r,l,t=s[i]; b.write('%03d\t%s\t%s\t%s\t%s\n'%(n,r,l,t,B[t.rstrip('?')]))
print(len(P),'places')
