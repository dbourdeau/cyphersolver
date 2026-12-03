import json,re,urllib.request
import scan3,scan5
from concurrent.futures import ThreadPoolExecutor
exec(open('gbl.py').read().split("for x in sorted")[0])
f=[x for x in f if x['v']!='view_no_pages' and (x['p'] is None or 500<=x['p']<=830)]
def t(x):
    i='bub_gb_'+x['id']
    try:n=json.load(urllib.request.urlopen('https://archive.org/metadata/%s/files'%i,timeout=40)).get('result')
    except Exception as e:return x,'err'
    if not n:return x,None
    return x,(scan3.run3(i),scan5.run5(i))
with ThreadPoolExecutor(3) as ex:R=list(ex.map(t,f))
a=[r for r in R if r[1] and r[1]!='err']
print(len(R),'on archive',len(a),'err',sum(r[1]=='err' for r in R))
for x,(r3,r5) in sorted(a,key=lambda r:-(r[1][1][0])):print(x['id'],x['y'],x['p'],x['t'][:30],r3[0],r5)
json.dump([x for x,r in R if not r or r=='err'],open('gbmiss.json','w'))
