"""CUL Add. 2255 f. 19v: can the signs be ankapallavi (varga, letter, vowel)? Signs named by shape, in order:
A B C || D E F | C X B B | T A   (the last two B's differ slightly; taken as one sign here).
Counts the readings left if each sign is one digit 1-9 and the dandas are ignored. No reading is claimed."""
from itertools import permutations
S='ABCDEFCXBBTA'; U=sorted(set(S))
V={1:'aāiīuūeai o'.split() and ['a','ā','i','ī','u','ū','e','ai','o'],2:['k','kh','g','gh','ṅ'],3:['c','ch','j','jh','ñ'],4:['ṭ','ṭh','ḍ','ḍh','ṇ'],5:['t','th','d','dh','n'],6:['p','ph','b','bh','m'],7:['y','r','l','v'],8:['ś','ṣ','s','h']}
M=['a','ā','i','ī','u','ū','e','ai','o']
R=set(); n=0
for p in permutations(range(1,10),len(U)):
    m=dict(zip(U,p)); o=[]
    for i in range(0,12,3):
        a,b,c=(m[x] for x in S[i:i+3])
        if a not in V or b>len(V[a]) or a==1: break
        o.append(V[a][b-1]+M[c-1])
    else: n+=1; R.add(''.join(o))
print(len(U),'signs;',n,'digit assignments fit;',len(R),'different readings')
print(sorted(R)[:10])
