import json,glob,re
seen={}
for f in sorted(glob.glob('dbbe/*.json')):
    d=json.load(open(f,encoding='utf8')); print('##',f,d.get('count'))
    for r in d['data']:
        if r['id'] in seen: continue
        seen[r['id']]=1
        m=r.get('manuscript') or {}
        s=json.dumps({k:v for k,v in r.items() if 'comment' in k},ensure_ascii=False)
        s=re.sub(r'<[^>]+>','',s)
        i=[x.start() for x in re.finditer('(?i)crypt|cipher|secret|encoded',s)]
        print(r['id'],m.get('name') if isinstance(m,dict) else m,'|',r.get('date') or r.get('date_floor_year'),'|',r.get('incipit','')[:60],'|',s[max(0,i[0]-250):i[0]+450] if i else s[:200])
