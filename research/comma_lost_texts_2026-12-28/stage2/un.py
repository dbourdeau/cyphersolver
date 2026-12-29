import json,sys,collections,numpy as np
from rd import *
R=[x for x in json.load(open('matched.json',encoding='utf8')) if 'ctl' not in x]
y=lambda r:int(str(r['nb'])[:4]) if str(r['nb'])[:4].isdigit() else 9999
for x in R:h=np.array(x['hits']);x['fr']=float((h>=8).mean());x['st']='known' if x['fr']>=.34 or h.max()>=15 else 'weak' if h.max()>=8 else 'none'
E=[x for x in R if y(x)<1200]
if __name__=='__main__':
    print('all',collections.Counter(x['st'] for x in R),'pre1200',collections.Counter(x['st'] for x in E),'mss with none pre1200',len({x['i'] for x in E if x['st']=='none'}))
    for t in('Latin 2627','Latin 1661','Latin 1622','Latin 1546','Latin 7558','Ms. 162','Latin 2450','Latin 14193','Clm 17142','Latin 6880','Latin 18408','Latin 15086'):
        for x in R:
            if x['ms'].endswith(t):print(t,x['start'],x['len'],x['st'],max(x['hits']),x['work'][:70])
    json.dump([dict(x) for x in E if x['st']=='none'],open('unmatched_early.json','w',encoding='utf8'),ensure_ascii=False)
