"""archive.org full-text search, many queries from a file; prints new hits. usage: fts.py queries.txt out.jsonl [per_page]"""
import sys, json, time, re, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
qs=[l.strip() for l in open(sys.argv[1],encoding='utf-8') if l.strip() and l[0]!='#']
n=int(sys.argv[3]) if len(sys.argv)>3 else 25
seen=set()
try:
    for l in open(sys.argv[2],encoding='utf-8'):
        r=json.loads(l); seen.add((r['id'],r['page']))
except FileNotFoundError: pass
o=open(sys.argv[2],'a',encoding='utf-8')
for q in qs:
    u="https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=%d&page=1&user_query=%s"%(n,urllib.parse.quote(q))
    b=None
    for k in range(7):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"manuscript-research-script/1.0"}),timeout=90))
            b=d["response"]["body"]["hits"]; break
        except Exception as e: err=e; time.sleep(6)
    if not b: print('##',q,'ERR',err); continue
    print('\n##',q,'| total',b.get('total'))
    for h in b['hits']:
        f=h['fields']; hl=h.get('highlight') or {}
        t=hl.get('text',[]) if isinstance(hl,dict) else []
        k=(f.get('identifier'),f.get('page_num'))
        if k in seen: continue
        seen.add(k)
        s=' // '.join(re.sub(r'\s+',' ',x) for x in t[:3])
        o.write(json.dumps({'q':q,'id':k[0],'page':k[1],'title':f.get('title'),'year':f.get('year'),'text':t},ensure_ascii=False)+'\n')
        print('-',k[0],'p',k[1],'|',str(f.get('title'))[:60],'|',f.get('year'),'|',s[:400].replace('{{{','[').replace('}}}',']'))
    o.flush(); time.sleep(2)
