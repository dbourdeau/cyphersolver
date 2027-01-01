"""Sum cipher (Abrahamyan no. 12): can the letters be cut into groups of 1-3 whose values add up to one letter's value, with rising use of pairs?
Prints how many adjacent pairs (from the 1st or the 2nd letter) add up to a letter value, against shuffles."""
import random
from arm_tables import A,V
inv={v:k for k,v in V.items()}
TX={'1028 l2':'իխնդրասկրաեդսպոսղազիսենադթկրադիէ','6201 last':'վշադպմբջիդէիրաա','470 116a':'ժձշխմստրհձ','470 85a':'աժմչպյսհշրրոբենմկէէ','470 95b':'սիաեավրգ','6208':'ռռմմճհչ','Julfa end':'բզլսչի','945':'յթկլծծկծծծյկթ','8956 line 1 (control, known sum cipher)':'ռռռռռսռռճճճճճճռժժռվ'}
def f(s,o): p=[inv.get(V[a]+V[b],'-') for a,b in zip(s[o::2],s[o+1::2])]; return sum(x!='-' for x in p),''.join(p)
random.seed(2)
for n,s in TX.items():
    r=max(f(s,0),f(s,1)); k=0
    for _ in range(5000):
        x=list(s); random.shuffle(x); k+=max(f(x,0),f(x,1))[0]>=r[0]
    print(f'{n:42}{r[0]} of {len(r[1])} pairs: {r[1]}   shuffles as good {k/5000:.2f}')
