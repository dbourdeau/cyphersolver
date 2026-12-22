import random,csv,sys
K=[(r[0],r[1],r[2].split('|')) for r in csv.reader(open(sys.argv[1]),delimiter='\t') if len(r)>2 and r[0].isdigit() and r[1] in 'ABC']
R=[(l.split('\t')[0].split('|'),l.split('\t')[1].split(',')) for l in open(sys.argv[2]).read().split('\n') if l]
def sim(a,b): return sum(x==y for x,y in zip(a,b))
common=[]
for w,n in R:
  g=[(k,gr) for k,gr,v in K if set(v)&set(w)]
  if g: common.append((w,n,g))
def score(ns): 
  s=[max(sim(a,k) for a in n for k,_ in g) for n,(w,_,g) in zip(ns,common)]
  return sum(x>=3 for x in s),sum(x==4 for x in s),sum(s)
for w,n,g in common: print(w,n,g,max(sim(a,k) for a in n for k,_ in g))
ns=[c[1] for c in common];print(len(common),'>=3, =4, sum',score(ns))
random.seed(1);P=[]
for _ in range(5000): random.shuffle(ns);P.append(score(ns))
for i in range(3): print('perm mean/max',sum(p[i] for p in P)/5000,max(p[i] for p in P))
