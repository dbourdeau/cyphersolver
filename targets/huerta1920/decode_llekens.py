rows="""15 45 53 08 33 66 11 44 68 26 29 66 05 42 76 01 43
72 16 39 76 23 42 72 23 43 64 24 33 68 10 41 58 01 44 68 10 39 76
24 42 64 14 51 26 29 75 01 31 64 26 39 68 15 40 68 25 33 64 08 28
01 36 64 06 29 69 23 44 58 14 51 56 17 04 55 01 37 64 25 38 77 02
51 66 17 36 57 23 28 68 15 38 76 10 33 76 11 28 64 15 37 72 01 38
57 14 51 56 08 36 68 03 11 49 78 23 29 56 23 27 64 12 33 57 23 36
56 05 64 25 29 33 16 51 56 12 36 77 09 29 75 23 27 78 10 44 55 23
43 68 10 51 67 01 43 72 13 45 72 15 33 59 23 09 75 11 28 68 09 23
17 19 92 23 43 64 24 29 56"""
sig=[int(x) for x in rows.split()]
print(len(sig))
import collections
st=[4,2,15,0]
def dec(st,s):return chr(97+(st[(s-1)//26]+(s-1)%26)%26)
for r4 in (0,):
    print(''.join(dec(st,s) for s in sig))
print(collections.Counter((s-1)//26 for s in sig))
# unigram fit per row
import math
fr=dict(zip('abcdefghijklmnopqrstuvwxyz',[12.5,1.4,4.7,5.9,13.7,0.7,1.0,0.7,6.2,0.4,0.1,5.0,3.1,7.0,8.7,2.5,0.9,6.9,7.2,4.6,4.0,1.0,0.1,0.2,0.9,0.5]))
lf={c:math.log((v+0.05)/100) for c,v in fr.items()}
best=[]
for r in range(4):
    ss=[s for s in sig if (s-1)//26==r]
    k=max(range(26),key=lambda k:sum(lf[chr(97+(k+(s-1)%26)%26)] for s in ss))
    best.append(k)
print([chr(97+k).upper() for k in best]);print(''.join(dec(best,s) for s in sig))
