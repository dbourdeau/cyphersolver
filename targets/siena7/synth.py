"""Synthetic letter with no. 7's run lengths and a 1450s Sienese key (5/5/5/5/4 vowel signs, 1 per consonant, doubles, nulls).
python synth.py TOK corpus seed nullrate noiserate > out.tok ; prints truth on stderr"""
import sys,re,random
tok,corp,seed,nr,er=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5])
rnd=random.Random(seed); runs=[]
for l in open(tok,encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    for p in re.split(r'\[[^\]]*\]',l):
        t=[x for x in p.split() if x!='.']
        if t: runs.append(len(t))
w=re.sub('[^a-z ]','',re.sub(r'\s+',' ',open(corp,encoding='utf-8',errors='ignore').read().lower()).replace('v','u').replace('j','i').replace('y','i').replace('k','c').replace('w','u').replace('x','s')).split()
p=rnd.randrange(len(w)//2,len(w)-3000); hom=dict(a=5,e=5,i=5,o=5,u=4); D='bcdfglmnprstz'
out=[];true={};pl=[]
for n in runs:
    t=[];s=''
    while len(t)<n:
        x=w[p]; p+=1; s+=x; i=0
        while i<len(x):
            if rnd.random()<nr: g='nul%d'%rnd.randrange(6); true[g]='_'; t.append(g)
            if i+1<len(x) and x[i]==x[i+1] and x[i] in D: v=x[i]*2; g=v; i+=2
            else: v=x[i]; g=v+str(rnd.randrange(hom.get(v,1))); i+=1
            true[g]=v; t.append(g)
    p+=3; out.append(t); pl.append(s)
al=sorted(true); 
L=[[ (rnd.choice(al) if rnd.random()<er else g) for g in t] for t in out]
print('\n'.join(' '.join(t) for t in L))
print('TRUTH',' | '.join(pl),file=sys.stderr); print('FIXES',','.join('%s:%s'%(g,true[g]) for g in ['l0','a0','n0','o0','e0','r0','i0','o1'] if g in true),file=sys.stderr)
