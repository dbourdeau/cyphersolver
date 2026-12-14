"""Reproduction script by Youngwoo Yoon (yyw0220-rgb), issue #2196 of 13 Dec 2026, unchanged except for this header.

Stdlib only, about 5 seconds. Prints the decoder output for each run, the five differences of 7107, the o/e counts
(47, 58, 64), the 4 July window (26 of 27 against next best 10) and the table-order searches (2,177,280 orders each:
64 against 62 for 7107, 50 against 47 for the May selection). `python3 check_files.py` ties this script to the files
of this folder. The searches test the order of the table, not the five emendations or the three names.
"""
from itertools import permutations
from collections import Counter
r = ['jkp','rst','bfh']
c = 'marbonile'
v = ['abcdefghi','jklmnñopq','rstuvwxyz']
K = {a+b:z for g,row in zip(r,v) for a in g for b,z in zip(c,row)}
def dec(s): return ''.join(K.get(s[i:i+2],'?') for i in range(0,len(s),2))
J = ('tosirbtahmtmfmpitipapohmtopmsbti' 'hmpohrpetohrpohmpetotiha'
     'pnhbpohapopbkohapepitopmpbti' 'pitipapohmtopmketihmpetohrpohmpetotipnhmpmtoprpehaprti')
P = 'nombrargobernadoresinterinosfuesedesignadogobernadorinterinofrancisco'
A = 'prtisohasljefmpmjrkesirokrsisokrsi?obrfmkm'
B = ('jmslfmjojlkosokbjofmjinsokbhinjab?pi'
     'pmfmbepnokipm?rjinroflpmkbsisrknri??p????e??k?pm?rjinro')
D = 'prsirofrhmkmjosrtrsifaslfmhbkopakmf'
U = ('jmslfmjojlkosokbjofmjinsokbhinjabapi'
     'pmfmbepnokipmsrjinroflpmkbsisrknripipmfmbepmkipmsrjinro')
assert len(B)==len(U)==91 and all(x in ('?',y) for x,y in zip(B,U))
T = U.replace('jin','jm').replace('hin','hm').replace('pno','pm')
G = ['petipakohm','tlhbkoasrpm','hopohmpmprhmfbfe']
for s in (J,A,B,D,U,T,*G): print(len(s),dec(s))
def hit(a,b): return sum(x==y for x,y in zip(a,b))
print([(i,x,y) for i,(x,y) in enumerate(zip(dec(J),P),1) if x!=y])
print([hit(dec(s),P) for s in (J.replace('o','e'),J.replace('e','o'),J)])
q=P[-27:]
print(sorted([(hit(dec(J)[i:i+27],q),i+1) for i in range(43)],reverse=True)[:2])
M=A[:30]+B[:20]+D[:34]+G[2]
Q='conspiracionconaprehendercontraellospruebaveracruz'
assert dec(M)==Q and len(J)==2*len(P)==138
def test(s,t):
    scores=Counter()
    for order in permutations(v):
        a=[[0]*9 for _ in c]
        for x,y,z in zip(s[::2],s[1::2],t):
            row=order[next(i for i,g in enumerate(r) if x in g)]
            if z in row: a[c.index(y)][row.index(z)]+=1
        for pi in permutations(range(9)):
            scores[sum(row[k] for row,k in zip(a,pi))]+=1
    print(sum(scores.values()),sorted(scores.items(),reverse=True)[:2])
test(J,P)
test(M,Q)
