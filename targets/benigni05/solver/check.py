import re,sys,subprocess,collections
sys.path.insert(0,'scripts'); from common import AL; A=AL+' '
from concurrent.futures import ThreadPoolExecutor
K=dict(zip('2 25 23 3 20 6 30 83 15 40 90 60 19 73 11 9 m 4 27 88 50 5 55 7 35 42 10 13 48 70 8 43'.split(),'t n l e a i g r o a k d a s m h e i v e z f i b o c w u q p p i'.split())); K['Y']='m'
def seqs(pg):
    t=''.join(l.split(' ',1)[1]+' ' if not l.rstrip().endswith('=') else l.rstrip()[:-1].split(' ',1)[1] for l in open('r4944/transcription.txt') if l[0] in pg)
    return re.sub(r'\{[^}]*\}',' | ',t).replace('[x]',' ').split()
def solve(name,toks,seeds=8,re_=60):
    used=sorted({z for z in toks if z!='|'}); S=len(used); seq=[S]
    for z in toks:
        q=S if z=='|' else used.index(z)
        if q!=S or seq[-1]!=S: seq.append(q)
    seq.append(S); open(f'work/{name}.txt','w').write(f'{S} {len(seq)}\n'+' '.join(map(str,seq)))
    def one(s):
        o=subprocess.run(['work/ann2','work/lm_seg.bin',f'work/{name}.txt',str(s),str(re_)],capture_output=True,text=True).stdout.split(); return float(o[1]),tuple(int(q) for q in o[2:])
    with ThreadPoolExecutor(8) as ex: r=sorted(ex.map(one,range(1,seeds+1)),reverse=True)
    return {u:A[k] for u,k in zip(used,r[0][1])},r[0][0],sum(x[1]==r[0][1] for x in r)
full,s,n=solve('c44',seqs('GH')); print('both pages',s,'same key from',n,'of 8 seeds; differs from the settled key at',{u:(full[u],K[u]) for u in full if full[u]!=K[u]})
for a,b in (('H','G'),('G','H')):
    k,s,n=solve('c44'+a,seqs(a)); T=[z for z in seqs(b) if z!='|']; cov=[z for z in T if z in k]
    print(f'key from page {a} alone (score {s}, {n}/8 seeds): on page {b} {len(T)} signs, {len(cov)} covered, {sum(k[z]==K[z] for z in cov)} as in the settled key')
C=collections.defaultdict(dict)
for l in open('wt/targets/teleki1678/key.tsv'):
    p=l.split('\t')
    if len(p)>4 and p[0]!='code': C[p[1]][p[2]]=p[3]
for f in C: 
    c=[z for z in K if z in C[f]]; print('teleki1678',f,'shared numbers',len(c),'same letter',sum(C[f][z]==K[z] for z in c))
