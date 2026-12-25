import sys,json; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pairs import get; from align import train
from seed import SEED
b,a=get()
cnt,res=train(b+[a],iters=5,seed=SEED)
json.dump({'cnt':cnt,'res':res},open('hop4033_run2.json','w'))
