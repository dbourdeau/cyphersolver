"""Are the signs numbers? Leaf turned 180 degrees, lines read left to right.
Each sign gets a rank (3 hundreds, 2 tens, 1 units) from its SHAPE in the Coptic epact numeral chart (Unicode U+102E1-102FB) and the
Genizah hand of ENA 3923.11; 0 = shape not settled, left out of every pair. In a list of numbers written high to low, hundreds
should be followed by tens and tens by units; in a cipher that gives numerals as letters there is no such order."""
import random
A='A? U50 H6 L? P20 K100 S? m2 N40 h8 Y? N40 O? T4 J30 h8 J30 m2 J30 h8'.split()
B='Z300 S? H6 S? H6 Z300 J30 h8 N40 Y3 F? m2 J30 m2 K100 U50 H6'.split()
C='K100 N40 T4 P20 T4 J30 m2 J30 m2 m2 V? E? P20 X? H6'.split()
def val(s): 
    v=''.join(c for c in s if c.isdigit()); return int(v) if v else 0
rank=lambda v:0 if v==0 else 1 if v<10 else 2 if v<100 else 3
L=[[rank(val(s)) for s in l] for l in (A,B,C)]
def good(L): return sum((a,b) in((3,2),(2,1),(3,1)) for l in L for a,b in zip(l,l[1:]))
def bare(L): # settled hundreds or tens not followed by a lower settled rank
    return sum(a in(2,3) and b!=0 and b>=a for l in L for a,b in zip(l,l[1:]))
sets=sum(x>0 for l in L for x in l); print('signs',sum(map(len,L)),'settled by shape',sets)
rev=[l[::-1] for l in L]; print('left to right: high-low pairs',good(L),'tens/hundreds followed by an equal or higher rank',bare(L)); print('right to left:',good(rev),bare(rev))
random.seed(1227); N=1000000; flat=[x for l in L for x in l]; pos=[i for i,x in enumerate(flat) if x]; vals=[flat[i] for i in pos]; n=[len(l) for l in L]; a=b=0; tot=0
for _ in range(N):
    random.shuffle(vals); f=flat[:]
    for i,v in zip(pos,vals): f[i]=v
    M=[f[:n[0]],f[n[0]:n[0]+n[1]],f[n[0]+n[1]:]]; g=good(M); tot+=g; a+=g>=good(L); b+=(bare(M)<=bare(L) and g>=good(L))
print('random orders of the settled signs:',N,'mean pairs',round(tot/N,2),'; as many pairs as ours:',a,'; and as few bare tens/hundreds:',b)
# 2. Fairer to a cipher: keep the text as it is, repeats included, and deal the ranks at random to the sign CLASSES.
cl=[[s for s in l] for l in (A,B,C)]
def run(unsettle,label):
    cr={s:(0 if s in unsettle else rank(val(s))) for l in cl for s in l}; base=[[cr[s] for s in l] for l in cl]; g0,b0=good(base),bare(base)
    keys=[k for k in cr if cr[k]]; rs=[cr[k] for k in keys]; N=200000; a=b=0
    for _ in range(N):
        random.shuffle(rs); d=dict(zip(keys,rs)); M=[[d.get(s,0) for s in l] for l in cl]; g=good(M); a+=g>=g0; b+=(g>=g0 and bare(M)<=b0)
    print(label,'pairs',g0,'bare',b0,'| ranks dealt to classes at random: as many pairs',round(a/N,5),'and as few bare',round(b/N,5))
run(set(),'all settled classes:')
run({'K100','P20'},'100 and 20 also left open:')
