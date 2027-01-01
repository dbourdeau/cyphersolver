"""Pack the dated letters of the site (docs/atlas.json) and the open catalogue entries (docs/atlas-open.json), and the archives searched."""
import json,sys,os,re
R=os.path.join(os.path.dirname(__file__),'..','..');D=lambda p:json.load(open(os.path.join(R,p),encoding='utf8'))
a,o,c=D('docs/atlas.json'),D('docs/atlas-open.json'),D('docs/coverage-sweeps.json')
P={**o['places'],**a['places']};names=[];ix={}
def pl(n):
    if n not in ix: ix[n]=len(names);names.append([n,round(P[n][0],3),round(P[n][1],3)])
    return ix[n]
ST={'solved':0,'found':0,'partial':1,'stuck':2}
L=[[pl(x['from']),pl(x['to']),int(x['year']),ST[x['st']],x['label'],x['slug']] for x in a['letters']]
L+=[[pl(x['at']),-1,x['y'],2,x['t'],x['id']] for x in o['letters']]
L.sort(key=lambda x:x[2])
sys.path.insert(0,os.path.join(R,'tools'))
try:
    import atlas_places as AP; G=AP.gazetteer(a)
except Exception as e: print('gazetteer',e);G=P
from towns import TOWNS
A=[];miss=[]
for x in c['archives']:
    if not x['sweeps']: continue   # only known to hold an item, never searched
    q=P.get(x['city']) or G.get(x['city']) or TOWNS.get(x['city'])
    if not q: miss.append((x['city'],x['country']));continue
    A.append([x['name'],x['city'],round(q[0],3),round(q[1],3),x['depth'],len(x['sweeps']),x['finds'],x['catalogue']])
# searched on 14 Nov 2026 (sweep_2026-11-14_africa_british_southafrica), missing from coverage-sweeps.json
A+=[['University of Cape Town Libraries','Cape Town',-33.96,18.46,'catalogue',1,0,0],['University of Pretoria repository','Pretoria',-25.755,28.23,'catalogue',1,0,0]]
json.dump({'places':names,'letters':L,'archives':A},open(os.path.join(R,'docs/secret-world/lights.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(names),len(L),len(A),'missing',len(miss),sorted(set(miss)))
