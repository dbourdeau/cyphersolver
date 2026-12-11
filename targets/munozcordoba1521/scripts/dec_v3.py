# Décodage V3-ARBITREE avec KEY-V3-GELEE + lexique V3 (COUPE=1) : par groupe, forme brute (ambiguïtés entre []) et 1re segmentation lexicale trouvée.
import os,sys,re
os.environ.setdefault('COUPE','1'); os.environ.setdefault('KEYF','KEY-V3-GELEE-1012.tsv')
src=open('measure_v3.py').read().split("if __name__")[0]; exec(src)
def segs(c):
    n=len(c); best=[None]*(n+1); best[0]=[]
    for i in range(n):
        if best[i] is None: continue
        for j in range(i+1,min(n,i+MAXW)+1):
            p=c[i:j]
            if (p in L or (COUPE and ((i==0 and p in SUF) or (j==n and p in PRE)))) and best[j] is None: best[j]=best[i]+[p]
    return best[n]
def dec(g):
    toks=[x for x in re.findall(r'X\([^)]*\)|\S+',g) if x!='.']
    raw=[];sets=[]
    for x in toks:
        alts=['X'+x[2:-1].split(':')[0].strip()] if x.startswith('X(') else x.split('|')
        s=[]
        for a in alts: s+= [v for v in K.get(a,[]) if v not in s]
        sets.append(s); raw.append(s[0] if len(s)==1 else ('['+'/'.join(s)+']' if s else '‹'+x+'›'))
    out=''.join(raw); hit=None
    if all(sets) and len(toks)>=1:
        cands={''}
        for s in sets:
            cands={c+v for c in cands for v in s}
            if len(cands)>5000: break
        for c in sorted(cands):
            r=segs(norm(c))
            if r: hit=' '.join(r); break
    return out,hit,len(toks)
for line in open(sys.argv[1],encoding='utf-8'):
    if ' | ' not in line or line.startswith('#'): 
        if line.startswith('# D.') or line.startswith('# T1 — PORTION'): print(line.strip())
        continue
    pre,body=line.rstrip('\n').split(' | ',1)
    parts=re.split(r'(\[clair[^\]]*\])',body); res=[]
    for p in parts:
        if p.startswith('[clair'): res.append('[CLAIR]'); continue
        for g in p.split('/'):
            if not g.strip(): continue
            o,h,n=dec(g); res.append(f'{o}={h}' if h else f'{o}=∅')
    print(pre,'|',' / '.join(res))
