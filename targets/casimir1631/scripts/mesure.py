# Single measurement of key K1 (polyphonic) on held-out Casimir letters. Usage: python3 -I mesure.py KEY LEX HELDOUT [--show]
import sys,random,itertools
key={}
for l in open(sys.argv[1]):
  if l.startswith('#') or not l.strip(): continue
  p=l.split('\t'); key[p[0]]=p[1]
lex=set(w.strip() for w in open(sys.argv[2]) if w.strip())
pref=set(w[:i] for w in lex for i in range(1,len(w)+1))
units=[];letter=None
for l in open(sys.argv[3]):
  if l.startswith('# LETTRE'): letter=l.split()[2]; continue
  g=l.strip().split('.')
  if any(x.startswith('K') for x in g): continue
  units.append((letter,g))
def readable(g,k):
  sets=[k[x] for x in g]
  # prefix-pruned search over readings
  def rec(i,pre):
    if i==len(sets): return pre in lex
    if pre and pre not in pref: return False
    for c in sets[i]:
      if rec(i+1,pre+c): return True
    return False
  return rec(0,'')
elig=[(L,g) for L,g in units if len(g)>=3 and all(x in key for x in g)]
excl=[(L,g) for L,g in units if len(g)>=3 and not all(x in key for x in g)]
def S(k): return sum(1 for L,g in elig if readable(g,k))/len(elig)
s=S(key)
print(f'units>=3 groups: eligible={len(elig)} excluded(unknown or ? group)={len(excl)}  S={s:.3f}')
for Lt in sorted({L for L,g in elig}):
  e=[g for L,g in elig if L==Lt]; print(' ',Lt,len(e),round(sum(1 for g in e if readable(g,key))/len(e),3))
rnd=random.Random(20261209); nums=sorted(key); vals=[key[n] for n in nums]; cs=[]
for _ in range(200):
  v=vals[:]; rnd.shuffle(v); cs.append(S(dict(zip(nums,v))))
mx=max(cs); print(f'controls N=200 max={mx:.3f} mean={sum(cs)/200:.3f} margin={s-mx:+.3f}')
print('VERDICT','PASS' if s>=0.85 and s>=mx+0.30 else 'FAIL','(S>=0.85 and S>=max+0.30)')
if '--show' in sys.argv:
  for L,g in elig: print(L,'.'.join(g),'OK' if readable(g,key) else '--')
