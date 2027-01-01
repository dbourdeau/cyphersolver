"""Berlin slav. 22 f. 275v: dotted numerals. + = dot above, - = dot below, '' = none. Control: shuffle the marks."""
import random
V={c:n for n,c in [(1,'а'),(2,'в'),(3,'г'),(4,'д'),(5,'е'),(6,'ѕ'),(7,'з'),(8,'и'),(9,'ѳ'),(10,'і'),(20,'к'),(30,'л'),(40,'м'),(50,'н'),(60,'ѯ'),(70,'о'),(80,'п'),(90,'ч'),(100,'р'),(200,'с'),(300,'т'),(400,'у'),(500,'ф'),(600,'х'),(700,'ѱ'),(800,'ѡ')]}
I={n:c for c,n in V.items()}
T=[('л',1),('з',1),('к',1),('ѕ',-1),('т',0),('к',-1),0,('ѯ',2),('п',-1),('о',1),('ъ',0),0,('з',1),('ѡ',0),('а',1),('п',1),('ѕ',-1),('т',0),('ѳ',-1),('ћ',0),('ъ',0)]
def dec(t):
    o=''
    for x in t:
        if not x: o+=' '; continue
        c,k=x
        if c not in V: o+=c; continue
        u=10**(len(str(V[c]))-1); o+=I.get(V[c]+k*u,'?')
    return o
print(dec(T), '| with one dot over ksi:', dec([('ѯ',1) if x==('ѯ',2) else x for x in T]))
f=lambda g:dec([x and g(x) for x in T])
print('dots reversed (above takes away):',f(lambda x:(x[0],-x[1])))
print('no dots:',f(lambda x:(x[0],0)),'| arch over the last p not counted:',dec([(c,0) if i==15 else (c,k) for i,x in enumerate(T) for c,k in [x or (' ',0)]]))
print('round letter as d, not theta:',f(lambda x:('д',x[1]) if x[0]=='ѳ' else x))
random.seed(1); ix=[i for i,x in enumerate(T) if x and x[1]]; hit=popa=0; N=100000
for _ in range(N):
    t=list(T); m=[t[i][1] for i in ix]; random.shuffle(m)
    for i,k in zip(ix,m): t[i]=(t[i][0],k)
    s=dec(t); popa+=' поп' in s; hit+=(' поп' in s and 'тић' in s)
print('control, marks shuffled:',popa,'with "поп",',hit,'with "поп" and "тић" of',N)
