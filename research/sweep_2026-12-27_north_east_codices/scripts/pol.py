import json,time,urllib.parse,urllib.request,sys,re
S={}
for t in ['XII w. rękopis','XI w. rękopis','X w. kodeks','IX w. rękopis','saec. XII','saec. XI','saec. IX','kodeks pergaminowy XII w.','Evangeliarium','Sacramentarium','rękopisy średniowieczne','Psalterium XII','Homiliae XII']:
    for p in range(3):
        u='https://polona.pl/api/search-service/search/simple?'+urllib.parse.urlencode({'query':t,'page':p,'pageSize':100,'sort':'RELEVANCE'})
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,data=b'{}',headers={'Content-Type':'application/json','User-Agent':'manuscript-research-script/1.0'}),timeout=60))
        except Exception as e: print('ERR',t,p,e); break
        n=0
        for h in d.get('hits',[]):
            f={}
            for g in ('basicFields','expandedFields','hiddenFields'):
                for k,v in (h.get(g) or {}).items(): f[k]=v.get('values')
            f['id']=h.get('objectId'); s=json.dumps(f,ensure_ascii=False); S[f['id']]=f
        print(t,p,d.get('totalElements'),len(S),flush=True); time.sleep(2)
        if d.get('last',True): break
json.dump(S,open('pol.json','w',encoding='utf-8'),ensure_ascii=False)
