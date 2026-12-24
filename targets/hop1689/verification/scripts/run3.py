import sys,json; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pairs import get; from align import train
b,a=get()
init=json.load(open('hop4033_run2.json'))['cnt']
cnt,res=train(b+a,iters=4,init=init)
json.dump({'cnt':cnt,'res':res},open('hop4033_run3.json','w'))
