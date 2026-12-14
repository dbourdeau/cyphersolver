import urllib.request,urllib.parse,re,time,html,json,os
D={}
def q(s):
  tot=0
  for st in range(1,81,20):
    u='https://www.google.com/books/feeds/volumes?'+urllib.parse.urlencode({'q':s,'start-index':st,'max-results':20})
    try:x=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read().decode('utf8','replace')
    except Exception as e: print(s,e);time.sleep(5);return tot
    es=x.split('<entry>')[1:]
    for e in es:
      g=lambda t:[html.unescape(re.sub('<[^>]+>','',y)) for y in re.findall(r'<%s[^>]*>(.*?)</%s>'%(t,t),e,re.S)]
      i=g('id')[0].rsplit('/',1)[-1];d=(g('dc:date') or [''])[0];y=int((re.findall(r'\d{4}',d) or [0])[0])
      pg=[int(re.findall(r'\d+',p)[0]) for p in g('dc:format') if 'page' in p]
      v=re.findall(r'viewability[^>]*#(view_\w+)',e)
      D[i]=dict(id=i,y=y,t=' '.join(g('dc:title')[-2:])[:90],a=(g('dc:creator') or [''])[0],p=pg[0] if pg else None,v=v[0] if v else '')
    tot+=len(es);time.sleep(1.2)
    if len(es)<20:break
  return tot
au=['entick','sheridan','walker','perry','johnson','bailey','fenning','barclay','browne union','fulton knight','jones','kenrick','ash','dyche','scott','marchant','buchanan','barlow','nares','alexander columbian','elliott','woodbridge','huntington','caleb alexander','barrow','martin','mason','webster','enfield','cobbin','vyse','ashburton','lemon','burn','allison','rider','trusler','wesley','murray']
qs=[f'{a} dictionary english language {y}' for a in au for y in ('','1800')]
qs+=[f'intitle:{w} intitle:dictionary' for w in ('english','spelling','pronouncing','pocket','miniature','royal','standard','new','complete','critical','etymological','union','columbian','school','expositor','orthographical','explanatory','universal')]
qs+=[f'english dictionary {y}' for y in range(1770,1811,2)]+[f'dictionary of the english language printed philadelphia {y}' for y in range(1786,1809,3)]+[f'pronouncing dictionary london {y}' for y in range(1786,1809,3)]
n=[(s,q(s)) for s in qs]
print(len(qs),sum(b for _,b in n),len(D));json.dump(D,open('gb.json','w'))
c=[x for x in D.values() if 1740<=x['y']<=1830]
print(len(c))
from collections import Counter;print(Counter(x['v'] for x in c))
