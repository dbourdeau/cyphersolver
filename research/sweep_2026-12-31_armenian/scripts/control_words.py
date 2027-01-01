"""Word controls (no corpus needed). 1295: chance that ANY table gives 'գրիգոր' in a shuffle of the letters.
1296: chance that a shuffle, read as two interleaved halves, contains the patron's name and title 'իշխանսարկաւա'."""
import random
from arm_tables import T,fence
random.seed(7); N=200000
s='իզչշիլշբլցշցվհլքշմժվմբզլսչի'; p='իխնակւդդրսնաևդուիաշասրաաջիքըկլզրղյշյ'; q='իխնդրասկրաեդսպոսղազիսենադթկրադիէ'
dec=lambda x:[''.join(t.get(c,c) for c in x) for t in T.values()]
print('1295 tables giving it:',[n for n,d in zip(T,dec(s)) if 'գրիգոր' in d]); h=0
for _ in range(N):
    x=list(s); random.shuffle(x); h+=any('գրիգոր' in d for d in dec(x))
print('shuffles',h,'of',N)
print('1295 plain :',dec(s)[2]); print('with 3 look-alike letters corrected (ի>մ, զ>ց, ք>բ):',dec('մցչշիլշբլցշցվհլբշմժվմբզլսչի')[2])
print('1296 line 1:',fence(p),len(p)); print('1296 line 2:',fence(q),len(q)); h=0;k=0
for _ in range(N):
    x=list(p); random.shuffle(x); f=fence(''.join(x)); h+='իշխան' in f; k+='իշխանսարկաւա' in f
print('shuffles with իշխան',h,'; with իշխանսարկաւա',k,'of',N)
