# rays of Schaffhausen Min. 48: 7 signs on a cycle; test against weekday letters of the new moons for each golden number
import itertools,random
cyc='INCYLES'; v={c:i for i,c in enumerate(cyc)}
rays={'A0':'INYL','A':'CYEICYLSNCLE','B':'YLSICYEINY??','C':'EINYEINCLEIN','D':'CYESINYLSICY','E':'CYEICY?INYLSI','F':'EINCLEINYLSI','G':'???EIN?LSICY'}
# standard Julian calendar golden numbers (Bede type): Jan..Dec days for each golden number
M=[31,28,31,30,31,30,31,31,30,31,30,31]
cum=[sum(M[:i]) for i in range(12)]
G={1:[(1,23),(2,21),(3,23),(4,21),(5,21),(6,19),(7,19),(8,17),(9,16),(10,15),(11,14),(12,13)]}
# full table from the usual calendar columns: day -> golden number, January
jan={1:3,3:11,5:19,6:8,8:16,9:5,11:13,12:2,14:10,16:18,17:7,19:15,20:4,22:12,23:1,25:9,27:17,28:6,30:14,31:3}
feb={2:11,3:19,4:8,6:16,7:5,9:13,10:2,12:10,14:18,15:7,17:15,18:4,20:12,21:1,23:9,25:17,26:6,28:14}
mar={1:3,3:11,5:19,6:8,8:16,9:5,11:13,12:2,14:10,16:18,17:7,19:15,20:4,22:12,23:1,25:9,27:17,28:6,30:14,31:3}
apr={2:11,4:19,5:8,7:16,8:5,10:13,11:2,13:10,15:18,16:7,18:15,19:4,21:12,22:1,24:9,26:17,27:6,29:14,30:3}
tab=[jan,feb,mar,apr]
def moons(g):
    # from the lunar year rule: Jan..Apr from the columns, then +30/29 alternately (May..Dec)
    d=[]
    for m,t in enumerate(tab):
        d+= [cum[m]+k for k,x in sorted(t.items()) if x==g]
    d=sorted(d)
    return d
for g in range(1,20): print(g,[x%7 for x in moons(g)],end=' ')
print()
# free test: does each ray agree with SOME sequence of steps 1/2, and how likely is that by chance?
def ok(s):
    val=[v.get(c) for c in s]; bad=0;n=0
    for a,b in zip(val,val[1:]):
        if a is None or b is None: continue
        n+=1; bad+= (b-a)%7 not in(1,2)
    return n,bad
tot=[ok(s) for s in rays.values()]; print({k:ok(s) for k,s in rays.items()}, sum(n for n,_ in tot), sum(b for _,b in tot))
raw={'A0':'INYL','A':'CYEICYLINCLE','B':'YLSICIEINYSI','C':'EINYEINCLEIN','D':'CYESINYLSICY','E':'CYEICY?INYLSI','F':'EINCLEINYLSI','G':'???EIN?LSICY'}
def best(rs):
    b=(99,)
    for p in itertools.permutations(cyc[1:]):
        w={c:i for i,c in enumerate((cyc[0],)+p)}
        bad=sum((w[y]-w[x])%7 not in(1,2) for s in rs for x,y in zip(s,s[1:]) if x in w and y in w)
        if bad<b[0]: b=(bad,''.join((cyc[0],)+p))
    return b
print('raw reading, best cycle',best(raw.values()))
random.seed(1); L=[]
for _ in range(60):
    rs=[]
    for s in raw.values():
        t=list(s); random.shuffle(t); rs.append(''.join(t))
    L.append(best(rs)[0])
print('shuffled within rays: min, mean',min(L),sum(L)/len(L))
