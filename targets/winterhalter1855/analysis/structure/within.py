from layout import *
from collections import Counter
import json
def test_groups(T,V):
    A=matrix(T,V,overlap)
    mixes=list(product(permutations(range(4)),permutations(range(4,7)),permutations(range(7,9))))
    combos=[a+b+c for a,b,c in mixes]
    scores=[sum(A[i][o]for i,o in enumerate(q)) for q in combos]
    best=[q for q,s in zip(combos,scores) if s==max(scores)]
    assert best==[(0,2,1,3,4,5,6,7,8)]
    return dict(observed=scores[0],cases=len(combos),best=max(scores),histogram=dict(Counter(scores)),all_best=[[labels[x] for x in q] for q in best])
if __name__=='__main__':
    data=[]
    for T,V in variants():
        x=[test_groups(T,V),test_groups(T,[[x for x in v if x not in {22,23,52}]for v in V])]
        data.append(x)
    print(data[0]);print(data[4])
    Path('within.json').write_text(json.dumps(data,indent=2))
