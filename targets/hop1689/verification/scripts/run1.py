import sys,json; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pairs import get; from align import train
b,a=get()
from seed import SEED
cnt,res=train(b,iters=6,seed=SEED)
json.dump(cnt,open('hop4033_cnt_body.json','w'))
for path in res:
    print(' '.join(f"{g}={s if s is not None else '∅'}" if g!='skipw' else f"<<{s}>>" for g,s in path)); print()
